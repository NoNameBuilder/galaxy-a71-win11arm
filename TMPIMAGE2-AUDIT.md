# TMPIMAGE2 audit — census remaining `tmp/phase-*` dirs (REPORT ONLY)

Lane TMPIMAGE2. REPORT ONLY — delete NOTHING this lane. NO EMULATION/QEMU,
NO builds, no git ops. Python harness only (`nice -n 10`, ≤60s).
Scratch only `tmp/phase-tmpimage2/` (census script, removed at end,
verified absent). Logs: `logs/phase-tmpimage2-*.log`.
Harness: `scripts/test-tmpimage2.py`.

Sources read: `DISKGUARD-AUDIT.md` (22 zero-size + 11 nonzero phase-*
dirs in its era, owner unknown class), `TMPRM1-AUDIT.md` (`phase-image`
deleted, method), live `tmp/` listdir. Primary evidence:
`logs/phase-tmpimage2-census.log` (per-dir size/count/mtime + every
owner-hunt hit line).

Method (census script, caps stated): per `tmp/phase-*` dir, depth≤2
`getsize` sum (depth1 files + depth2 files in immediate subdirs only),
file count, newest mtime date; per-dir file cap 20000 (CAP-SKIP token
if exceeded — no cap hit this lane). Owner hunt: grep of the dir-name
token in root `*.md` (334 files read, each ≤512KB cap, none skipped)
→ hit lines in census log or NO-HIT. Classes: ACTIVE-SCRATCH (mtime
today 2026-12-12 AND audit-hint lane may be running — conservative) /
STALE-CANDIDATE (owner audit has cleanup promise + old mtime) /
UNKNOWN. Census ALL phase-* dirs (no active-lane exclusion), this
lane's own scratch excepted from totals (row noted separately).
Concurrent churn during census: dirs seen in the initial listdir
(`phase-feedweb4`, `phase-release3`) were absent at census time and
`phase-health7` had appeared — counts/sizes below are the census-log
snapshot, and the harness does not assert a live recount.

Tokens as found (census snapshot):

- NONZERO_PHASE_DIRS_EXCL_SELF 9
- NONZERO_TOTAL_B_EXCL_SELF 8042056
- STALE_CANDIDATE_COUNT 3
- UNKNOWN_NONZERO_COUNT 6
- ZERO_PHASE_DIRS 22
- PHASE_IMAGE_ABSENT: `tmp/phase-image` absent (deleted by TMPRM1,
  verified False at census; `PHASE_IMAGE_EXISTS False` in census log)
- DISKGUARD-era names absent at census: `phase-image` (TMPRM1-deleted),
  `phase-feedtoml`, `phase-push69`, `phase-release2`

## Nonzero phase-* dirs (depth≤2; deep_skipped = subdirs below depth2 not counted → size PARTIAL where >0)

| Path | Size B (depth≤2) | Files | Newest mtime | Deep skipped | Owner hunt (root *.md) | Class |
|---|---:|---:|---|---:|---|---|
| tmp/phase-pack10 | 5816676 | 3 | 2026-12-11 | 1 | NO-HIT owner (only CLEANUP-AUDIT census + DISKGUARD census hits) | UNKNOWN |
| tmp/phase-fd10 | 1668659 | 12 | 2026-12-11 | 12 | FD10-PLAN.md:69,173 default scratch `tmp/phase-fd10`; cleanup line FD10-PLAN.md:260 is for `phase-fd10prep` only (token-substring hits are mostly `phase-fd10prep`) | UNKNOWN |
| tmp/phase-prodimg2 | 161718 | 5 | 2026-12-11 | 0 | PRODIMG2-AUDIT.md:5-6,111-112 "removed at lane end (harness recreates `test-prodimg2/` on demand)"; IMAGE-E2E-AUDIT.md:133 same | STALE-CANDIDATE |
| tmp/phase-sectouch | 155793 | 1 | 2026-12-11 | 0 | NO-HIT owner (only DISKGUARD census + DOCPUSH-AUDIT.md:52 sparse-checkout mention) | UNKNOWN |
| tmp/phase-ipa | 117808 | 2 | 2026-12-11 | 0 | NO-HIT owner (hits are `phase-ipa-check-*` log names in ACPI-CHECK.md + CLEANUP/DISKGUARD census) | UNKNOWN |
| tmp/phase-vendrv | 77821 | 4 | 2026-12-11 | 1 | VENDRV-AUDIT.md:4-5,208-210 "removed at lane end and recreated by the harness on demand" | STALE-CANDIDATE |
| tmp/phase-fd9 | 15792 | 1 | 2026-12-11 | 2 | FD9-REPORT.md:232-234 "Scratch `tmp/phase-fd9/` … removed at end of lane; harness rebuilds … on demand" | STALE-CANDIDATE |
| tmp/phase-fvsize | 15792 | 1 | 2026-12-11 | 0 | NO-HIT (only DISKGUARD-AUDIT.md:138,220 census rows) | UNKNOWN |
| tmp/phase-drivers2 | 11997 | 5 | 2026-12-11 | 8 | DRIVERS-AUDIT.md:183-184 "clones removed at lane end" BUT later audits treat `tmp/phase-drivers2/moorea-pristine` as live default BSP source (VENDORPOP-AUDIT.md:21 present, 109 INFs, no re-clone; stage-drivers default `--src`) — promise superseded, depth≤2 size is NOT the tree size (CLEANUP-AUDIT.md:28 full walk 430722241) | UNKNOWN |

Self row (excluded from counts/totals): `tmp/phase-tmpimage2` —
ACTIVE-SCRATCH, this lane's census scratch (mtime 2026-12-12).

`tmp/stockxbl` NEVER (size/names only, no deep census): names
`_FirmwareInfo_Samfw.com.txt` (719 B) + `xbl.elf` (4194304 B),
depth1 file sum 4195023.

Zero-size phase-* dirs: ZERO_PHASE_DIRS 22 — phase-audiostk,
phase-checkfix, phase-dispdxe, phase-fd10prep, phase-fd11prep,
phase-feedrestore3, phase-hang, phase-health7, phase-heap2int,
phase-merge7, phase-merge8, phase-muperfect, phase-preinj,
phase-prodimg, phase-rtcflash, phase-seclog, phase-spkamp,
phase-taswin, phase-touch, phase-wimstage, phase-winhostspec,
phase-winpechk (count-only; of these phase-feedrestore3,
phase-health7, phase-winpechk have mtime 2026-12-12, the rest
2026-12-11 — empty today is not proof of abandonment, DISKGUARD §5).

## Candidate spec list (STALE-CANDIDATE only — coordinator decides)

| Path | Size B (depth≤2, re-guard before any deletion) |
|---|---:|
| tmp/phase-prodimg2 | 161718 |
| tmp/phase-vendrv | 77821 |
| tmp/phase-fd9 | 15792 |

Stale total: 255331 B. UNKNOWN nonzero (not candidates): 6 dirs /
7786725 B — coordinator/user decide lane-by-lane; `phase-drivers2`
must not be judged by its 11997 depth≤2 partial size.

## Harness / seed / cleanup

`scripts/test-tmpimage2.py` (stdlib, `nice -n 10`): audit tokens
(NONZERO_PHASE_DIRS_EXCL_SELF 9, NONZERO_TOTAL_B_EXCL_SELF 8042056,
STALE_CANDIDATE_COUNT 3, UNKNOWN_NONZERO_COUNT 6, ZERO_PHASE_DIRS 22,
PHASE_IMAGE_ABSENT, the 3 stale path+size rows, stockxbl NEVER token),
live checks (`tmp/phase-image` absent assert, `tmp/stockxbl` isdir).

- Normal: PASS rc0 (`logs/phase-tmpimage2-harness.log`).
- Seed `--seed` (copy `tmp/phase-tmpimage2/seed-audit.md`, count token
  flipped 9→999): FAIL rc1 expected (`logs/phase-tmpimage2-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-tmpimage2-harness-postclean.log`),
  seed FAIL rc1 (`logs/phase-tmpimage2-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage2-cleanup.log` + final check).

Deliverables only: this audit, `scripts/test-tmpimage2.py`,
`logs/phase-tmpimage2-*.log`.
