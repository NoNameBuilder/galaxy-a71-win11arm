# PUSH120 — commit+push since PUSH119

## STEP0
- HEAD (expected, actual): `7c05f151f2e9d278df7400ed230eb3ccae8faa78` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 13 files, 202574 B (`PHONE-READY.md` modified vs HEAD; other 12 absent vs HEAD):
  - `PUSH119-AUDIT.md` (3239 B)
  - `scripts/test-push119.py` (9768 B)
  - `GUIDE44-AUDIT.md` (6788 B)
  - `scripts/test-guide44.py` (4785 B)
  - `PHONE-READY.md` (4724 B)
  - `PHONEREADY2-AUDIT.md` (14801 B)
  - `scripts/test-phoneready2.py` (9476 B)
  - `RELEASE29-AUDIT.md` (33944 B)
  - `scripts/test-release29.py` (23621 B)
  - `acpi/HANGSYNTH33-AUDIT.md` (39475 B)
  - `scripts/test-hangsynth33.py` (20338 B)
  - `ASSETS33-AUDIT.md` (18823 B)
  - `scripts/test-assets33.py` (12792 B)
- Total 202574 B < 1 MiB. No ambiguity; no missing candidate.
- `scripts/test-phoneready2.py` derivation: STEP0-derived AND `SHAFIX51-AUDIT.md` present/landed at STEP0 (complete audit; file sha256 `7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23` == SHAFIX51 post-fix sha). Included. `SHAFIX51-AUDIT.md` itself was not a candidate — excluded, absent from commit.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: STATUS39 pair, RELEASE30 pair, `acpi/HANGSYNTH34-AUDIT.md`+`scripts/test-hangsynth34.py`, ASSETS34 pair, ASSETS35 pair, HEALTH55 pair, HEALTH56 pair, TMPIMAGE23 pair, `SHAFIX51-AUDIT.md`.
- Absent at initial STEP0 scan (diff token only): HANGSYNTH35 pair (`acpi/HANGSYNTH35-AUDIT.md`, `scripts/test-hangsynth35.py` absent). TMPIMAGE24 pair also absent at initial STEP0 scan, present untracked by harness-write scan — excluded either way, absent from commit tree/diff.
- Tracked modified, excluded from commit (blob unchanged parent..commit): `acpi/ASSERTSCAN-AUDIT.md` (+`scripts/test-assertscan.py` on disk), HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <13 derived whitelist>` only. Staged list == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `d588535fab70649c2aecb8de506a7b6cf8a80d44`
  - Subject: `work: guide44 phone-ready S1/S2 fold, phoneready2 stale list, release29, hangsynth33, assets33, push119 record`
  - Parent: `7c05f151f2e9d278df7400ed230eb3ccae8faa78`
  - Diff: exactly 13 files, 202574 B, 3056 insertions, 5 deletions.
- Push: no-force, `7c05f15..d588535 HEAD -> main`. `git ls-remote origin HEAD` == `d588535fab70649c2aecb8de506a7b6cf8a80d44` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push120.py` (stdlib only): whitelist in commit/HEAD tree 13/13, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree+diff), blobs ≤1 MiB total 202574 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push120.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push120-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push120-pass.log`.
- Scratch `tmp/phase-push120/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push120-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH120-AUDIT.md` (this file)
- `scripts/test-push120.py`
- `logs/phase-push120-seed.log`, `logs/phase-push120-pass.log`, `logs/phase-push120-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
