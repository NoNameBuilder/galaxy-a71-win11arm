# PUSH334 — commit+push since PUSH333

## STEP0
- HEAD (expected, actual): `45f930a234a6776dfc14f185b738e604ccb5483a` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 18 files (16 absent vs HEAD, 2 modified vs HEAD):
  - `PUSH333-AUDIT.md` (4961 B, absent vs HEAD)
  - `scripts/test-push333.py` (11562 B, absent vs HEAD)
  - `FUZZFIX3-AUDIT.md` (7224 B, absent vs HEAD)
  - `scripts/test-fuzzfix3.py` (12271 B, absent vs HEAD)
  - `scripts/stage-drivers.py` (30931 B, modified vs HEAD, FUZZFIX3 fix)
  - `scripts/extract-stock-drivers.py` (8711 B, modified vs HEAD, FUZZFIX3 fix)
  - `STATUS233-AUDIT.md` (53160 B, absent vs HEAD)
  - `scripts/test-status233.py` (17441 B, absent vs HEAD)
  - `RELEASE294-AUDIT.md` (32050 B, absent vs HEAD)
  - `scripts/test-release294.py` (15118 B, absent vs HEAD)
  - `HEALTH298-AUDIT.md` (23976 B, absent vs HEAD)
  - `scripts/test-health298.py` (14261 B, absent vs HEAD)
  - `ASSETS316-AUDIT.md` (32476 B, absent vs HEAD)
  - `scripts/test-assets316.py` (29589 B, absent vs HEAD)
  - `TMPIMAGE337-AUDIT.md` (12604 B, absent vs HEAD)
  - `scripts/test-tmpimage337.py` (4076 B, absent vs HEAD)
  - `acpi/HANGSYNTH220-AUDIT.md` (132670 B, absent vs HEAD)
  - `scripts/test-hangsynth220.py` (12400 B, absent vs HEAD)
- Candidates checked: 18 expected, 18 derived at final STEP0, all included. Transient files during derivation: `scripts/test-status233.py` absent at first derivation (17 derived), appeared (17307 B) in poll 1 then grew to 17441 B; `STATUS233-AUDIT.md` grew 53018 → 53160 B in poll 2. Polled 5×12 s repeatedly (`logs/phase-push334-step0-poll.log`); poll 3 all 5 snapshots identical (all 18 candidates, sizes/hashes unchanged) before staging; staged blobs == disk at commit. Per-file included/excluded for expected candidates: all 18 listed above included; none of the expected candidates excluded. `scripts/pack-bootimg.py`/`scripts/make-gpt.py` present but live==HEAD at STEP0 (unmodified), so not derived. Actual list governs.
- Total committed blobs 455481 B < 1 MiB.

## Exclusions (final STEP0 actual)
- Present on disk at final STEP0, not staged (in-flight successor lanes, excluded per file): `STATUS234-AUDIT.md` (`scripts/test-status234.py` absent then), `RELEASE295-AUDIT.md`, `scripts/test-release295.py`, `HEALTH299-AUDIT.md` (`scripts/test-health299.py` absent then), `ASSETS317-AUDIT.md`, `scripts/test-assets317.py`, `TMPIMAGE338-AUDIT.md`, `scripts/test-tmpimage338.py`, `TMPIMAGE339-AUDIT.md`, `scripts/test-tmpimage339.py`, `acpi/HANGSYNTH221-AUDIT.md`, `scripts/test-hangsynth221.py` (12 lane files present; 7 lanes). Present lane tokens tree-scoped (`STATUS234`, `RELEASE295`, `HEALTH299`, `ASSETS317`, `TMPIMAGE338`, `TMPIMAGE339`, `HANGSYNTH221`).
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified, not staged), `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh` (modified, not staged), `scripts/test-winpe-image.py` (modified, not staged).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <18 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; no excluded, <1 MiB, 455481 B; staged blobs == disk).
- Commit: `388d1dd8b4407f13e76aae492765a3e042a04d4f`
  - Subject: `work: push333 record, fuzzfix3 stage/extract guards, status233, release294, health298, assets316, tmpimage337, hangsynth220` (adjusted from suggested subject to actual list: added `release294`, `hangsynth220`)
  - Parent: `45f930a234a6776dfc14f185b738e604ccb5483a`
  - Diff: exactly 18 files, 455481 B, 3211 insertions, 20 deletions.
- Push: no-force, `45f930a..388d1dd main -> main`. `git ls-remote origin HEAD` == `388d1dd8b4407f13e76aae492765a3e042a04d4f` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057`
- `scripts/pack-bootimg.py`: `d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a` (STEP0 LIVE, unchanged)
- `scripts/make-gpt.py`: `703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0` (STEP0 LIVE, unchanged)
- `scripts/stage-drivers.py` (HEAD): `9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5` (FUZZFIX3 NEW; old pin `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39` superseded)
- `scripts/extract-stock-drivers.py` (HEAD): `c437d61a6c55d35d981f9087e33945dfe11641cb1eae6659f4673e691dc50916`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push334.py` (stdlib only): whitelist in commit/HEAD tree 18/18, show/diff == whitelist, pinned sha256 (HEAD+commit, incl. stage-drivers NEW + extract-stock-drivers), exclusions absent (present-lane tokens in COMMIT tree, excluded lanes + ASSERTSCAN/HOLDs + `config/a71.env`/`vendor`/`out`/`tmp`/`logs` in diff), blobs ≤1 MiB total 455481 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push334.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push334-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push334-pass.log`.
- Scratch `tmp/phase-push334/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push334-cleanup.log`, `logs/phase-push334-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH334-AUDIT.md` (this file)
- `scripts/test-push334.py`
- `logs/phase-push334-step0-poll.log`, `logs/phase-push334-seed.log`, `logs/phase-push334-pass.log`, `logs/phase-push334-cleanup.log`, `logs/phase-push334-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
