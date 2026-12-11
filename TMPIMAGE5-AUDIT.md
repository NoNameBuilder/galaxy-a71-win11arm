# TMPIMAGE5 audit — `tmp/phase-*` census #5 (REPORT ONLY)

Lane TMPIMAGE5. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed no timeout; depth≤2 listing, names/sizes/mtimes
only, no content reads inside `tmp/` dirs). Scratch only
`tmp/phase-tmpimage5/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage5-*.log`. Harness:
`scripts/test-tmpimage5.py`.

Sources read: `TMPIMAGE4-AUDIT.md` (6 nonzero dirs 7622662 B
depth≤2; active-unknowns fd10/drivers2/pack10/ipa unchanged
sizes then), `TMPRM1-AUDIT.md` (phase-image 540104008 deleted),
`TMPRM2-AUDIT.md` (3 deleted 255331 B),
`TMPRM3-AUDIT.md` (phase-sectouch+phase-fvsize 171585 deleted),
`TMPRM4-AUDIT.md` (UniXNU feed caches R1-R8 347161698 deleted,
outside this project `tmp/` — no phase-* targets), live `tmp/`
listdir + sibling audit/log snapshot in census log. Primary
evidence: `logs/phase-tmpimage5-census.log` (probe
2026-12-12T01:33:02+02:00).

R09FD4 sibling snapshot-or-absent: `R09FD4-AUDIT.md` ABSENT at
census (`R09FD4_AUDIT_EXISTS False`, glob empty); sibling logs
present (3: phase-r09fd4-depprobe/gate/scriptdiff.log). Scratch
`tmp/phase-r09fd4` PRESENT, dir mtime at probe instant
2026-12-12T01:32:50+02:00 (age 0.00 h, actively changing) —
classified ACTIVE-HEAVY per lane instruction, touched only by
read-only `du -sb`/depth≤2 listing, size recorded only
(depth≤2 23916 B, du 49055 B at probe instant, volatile).

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7654524
- NONZERO_TOTAL_BYTES_DU 1366826687
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- R09FD4_SCRATCH_PRESENT True
- R09FD4_AUDIT_EXISTS False

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-4 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (see muperfect caveat below). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage5` excluded.

Classification rule applied exactly as briefed: ACTIVE =
lane in flight per live audit/log siblings (r09fd4, health14,
release8, guide33, status7, shafix36, push81 — names varied by
live siblings, see below); STALE-CANDIDATE = not in active set
AND mtime older than 24h at probe (cutoff
2026-12-11T01:33:02+02:00; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table); all other <24h dirs
ACTIVE-UNKNOWN, conservatively not candidates this lane.

## Sibling active-set snapshot (live at probe)

From census log SIBLING lines:

- r09fd4: audit ABSENT, logs 3, scratch present today →
  ACTIVE-HEAVY (see above).
- health14: audit present, logs 17, no `phase-health14` dir.
- release8: audit present, logs 6, no `phase-release8` dir.
- guide33: audit ABSENT, logs 0 at probe, `phase-guide33`
  present today (census.json 11370) → ACTIVE.
- status7: audit present (`STATUS7-AUDIT.md`), logs 1,
  `phase-status7` present today (inventory.py 4098) → ACTIVE
  (today-mtime scratch, briefed in-flight set).
- shafix36: audit ABSENT, logs 11, no `phase-shafix36` dir.
- push81: audit ABSENT, logs 4, `phase-push81` present today
  (empty) → ACTIVE.

## Delta vs TMPIMAGE4

TMPIMAGE4 unknowns unchanged at depth≤2 (exact byte match):
`tmp/phase-fd10` 1668659, `tmp/phase-drivers2` 11997,
`tmp/phase-pack10` 5816676, `tmp/phase-ipa` 117808 — all
PRESENT-UNCHANGED (full `du -sb` now recorded: fd10 929689528,
drivers2 430722241, pack10 6232587, ipa 117808 — deep trees
below depth2 explain du ≫ depth2 for fd10/drivers2).
TMPIMAGE4's other nonzero dirs `phase-feedhash` (3766) and
`phase-tmprm3` (3756) now ABSENT from listdir (owner-cleaned;
total listdir still 40 names only by churn: new phase-guide33,
phase-push81, phase-r09fd4, phase-status7; gone also zero dirs
phase-push73, phase-release4). Depth≤2 nonzero total
7622662 → 7654524 (+31862 = new guide33 11370 + r09fd4 23916 +
status7 4098 − feedhash 3766 − tmprm3 3756).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 01:33:02.

| Dir | du -sb B | Depth≤2 B | Files | Deep | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---:|---|---|---|
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 1 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | ACTIVE-UNKNOWN (<24h, 5.10h) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | ACTIVE-UNKNOWN (<24h, 5.11h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 0 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 5.84h) |
| tmp/phase-r09fd4 | 49055 | 23916 | 2 | 1 | 2026-12-12T01:32:50+02:00 | 2026-12-12T01:32:50+02:00 | ACTIVE-HEAVY |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 8 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | ACTIVE-UNKNOWN (<24h, 6.46h dir / 3.60h newest) |
| tmp/phase-guide33 | 11370 | 11370 | 1 | 0 | 2026-12-12T01:32:06+02:00 | 2026-12-12T01:32:06+02:00 | ACTIVE |
| tmp/phase-status7 | 4098 | 4098 | 1 | 0 | 2026-12-12T01:32:12+02:00 | 2026-12-12T01:32:12+02:00 | ACTIVE |
| tmp/phase-amssrecover | 0 | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ACTIVE-UNKNOWN (<24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ACTIVE-UNKNOWN (<24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ACTIVE-UNKNOWN (<24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ACTIVE-UNKNOWN (<24h) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ACTIVE-UNKNOWN (<24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ACTIVE-UNKNOWN (<24h) |
| tmp/phase-hang | 0 | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ACTIVE-UNKNOWN (<24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ACTIVE-UNKNOWN (<24h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ACTIVE-UNKNOWN (<24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ACTIVE-UNKNOWN (<24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 1 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ACTIVE-UNKNOWN (<24h; depth≤2 zero, du nonzero below depth2) |
| tmp/phase-preinj | 0 | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ACTIVE-UNKNOWN (<24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ACTIVE-UNKNOWN (<24h) |
| tmp/phase-push81 | 0 | 0 | 0 | 0 | 2026-12-12T01:32:44+02:00 | 2026-12-12T01:32:44+02:00 | ACTIVE |
| tmp/phase-rtcflash | 0 | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ACTIVE-UNKNOWN (<24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ACTIVE-UNKNOWN (<24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ACTIVE-UNKNOWN (<24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ACTIVE-UNKNOWN (<24h) |
| tmp/phase-touch | 0 | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ACTIVE-UNKNOWN (<24h, 5.71h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ACTIVE-UNKNOWN (<24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ACTIVE-UNKNOWN (<24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ACTIVE-UNKNOWN (<24h) |

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2). Nonzero depth≤2 total
7654524 B; nonzero `du -sb` total 1366826687 B (fd10 +
drivers2 deep trees dominate; muperfect du 322831 below
depth2 excluded from that nonzero-depth2 total — incl. it
all-phase du total 1367149518 B). Oldest dir mtime in census
is phase-drivers2 2026-12-11T19:05:26+02:00 (6.46h old);
oldest newest-mtime is phase-touch / phase-ipa ~5.8h — every
dir is <24h by both measures, none crosses cutoff
2026-12-11T01:33:02+02:00.

## KEEPER

`tmp/stockxbl` PRESENT (isdir), `tmp/stockxbl/xbl.elf`
PRESENT, 4194304 B, mtime 2024-02-29T09:57:41+02:00
(preserved stock mtime, not activity). STOCKXBL_PRESENT True,
STOCKXBL_XBL_ELF_PRESENT True. LIVE build input — NEVER a
candidate, excluded from all phase-* counts/totals above.

## Stale-candidate spec list (coordinator decides — NONE)

No dir meets STALE-CANDIDATE (not-active AND >24h): every
non-active dir is <24h old by dir mtime and by newest
depth≤2 mtime (exact mtimes in table). Spec list empty:

| Path | Size B (du / depth≤2) |
|---|---:|
| (none) | 0 |

STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0
(0 B on either measure). Note for a future census: the
2026-12-11-evening dirs (pack10/fd10/ipa/drivers2/touch,
19:05–21:56) cross 24h on 2026-12-12 evening if
owners do not clean them first — re-census then before any
deletion decision. Nothing deleted this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage5.py` (stdlib, `nice -n 10`): audit
tokens (PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7654524,
NONZERO_TOTAL_BYTES_DU 1366826687, STALE_CANDIDATE_COUNT 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True,
R09FD4_AUDIT_EXISTS False, REPORT ONLY, fd10/drivers2/pack10/
ipa dirname tokens), live assert (`tmp/stockxbl/xbl.elf`
present as file).

- Normal: PASS rc0 (`logs/phase-tmpimage5-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage5/seed-audit.md`,
  stale count token flipped 0→999): FAIL rc1 expected
  (`logs/phase-tmpimage5-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage5-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage5-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage5-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage5.py`,
`logs/phase-tmpimage5-*.log`.
