# TMPIMAGE20 audit — `tmp/phase-*` census #20 (REPORT ONLY)

Lane TMPIMAGE20. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs). Scratch only
`tmp/phase-tmpimage20/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage20-*.log`. Harness:
`scripts/test-tmpimage20.py`.

Sources read: `TMPIMAGE19-AUDIT.md` (27 dirs excl. own, 5 nonzero
7642486 B depth≤2 / 1366789510 B du, 22 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio crossings 2026-12-12T20:26:37+02:00
fd10 / 2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00
pack10, 17.718/19.222/17.722h remaining then at its 02:43:33 probe,
conditional 1366644356 B), `ASSETS32-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below, scratch PRESENT;
carried `ASSETS31-AUDIT.md` DF_FREE 8794296320, ASSETS30 start
8794882048, ASSETS29 end 8406749184, TMPIMAGE19 probe 8795750400,
no carried tokens used live), live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage20-census.log` (probe
2026-12-12T02:45:44+02:00, cutoff 2026-12-11T02:45:44+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
hangsynth31 audit PRESENT 37435 B logs 4 scratch ABSENT;
health52 audit PRESENT 16321 B logs 18 scratch ABSENT;
release28 audit PRESENT 34443 B logs 2 scratch PRESENT;
push115 audit PRESENT 6310 B logs 8 scratch ABSENT;
status36 audit ABSENT logs 1 scratch PRESENT;
stocksess3 audit PRESENT 9773 B logs 0 scratch ABSENT;
assets32 audit ABSENT logs 1 scratch PRESENT;
assets31 audit PRESENT 19054 B logs 8 scratch ABSENT;
tmpimage20 audit ABSENT logs 1 scratch PRESENT;
tmpimage19 audit PRESENT 16232 B logs 6 scratch ABSENT.
ACTIVE_NAMES phase-hangsynth31 phase-health52 phase-release28
phase-push115 phase-status36 phase-stocksess3 phase-assets32
phase-tmpimage20.
Only phase-release28 phase-status36 phase-assets32 present as
briefed-ACTIVE phase-* dirs at census snapshot (3 of 7 briefed;
hangsynth31/health52/push115/stocksess3 audits landed, scratch
cleaned, no dir). Own `phase-tmpimage20` excluded from counts.
Churn inside census minutes: push115 audit landed between
02:44 pre-check (absent) and 02:45:44 probe (present 6310 B);
phase-hangsynth31/phase-assets31 dirs seen at TMPIMAGE19 probe,
absent at this probe (owner-cleaned).

Disk dip watch: census-live DF_FREE_LIVE 8785829888 at probe
(census log). ASSETS31 carried token 8794296320 above; ASSETS30
start token 8794882048 carried above; ASSETS29 end 8406749184
carried above; TMPIMAGE19 probe 8795750400 carried above.
Arithmetic: 8785829888-8795750400=-9920512
Arithmetic: 8785829888-8794296320=-8466432
Arithmetic: 8785829888-8794882048=-9052160
Arithmetic: 8785829888-8800714752=-14884864
Arithmetic: 8785829888-8406749184=379080704
Live free below TMPIMAGE19 probe by 9920512 B and below
ASSETS31 carried by 8466432 B; DF volatile, no per-lane
attribution, re-measure live before any build.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 21
- NONZERO_TOTAL_BYTES_DEPTH2 7633376
- NONZERO_TOTAL_BYTES_DU 1366780400
- ALL_PHASE_DU_TOTAL 1367103231
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-19 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (21; incl. `phase-muperfect` du 322831 below
depth2, no briefed-ACTIVE zero dir present at snapshot,
briefed-ACTIVE release28/status36/assets32 are nonzero).
`phase-*.txt` files and other non-dir `tmp/` entries excluded
from phase-* dir counts. Own scratch `phase-tmpimage20`
excluded. Deep = walk entry count below depth≤2 dirs
(indicator only).

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (hangsynth31/health52/release28/
push115/status36/stocksess3/assets32 + own — only release28/
status36/assets32 present as phase-* dir at census snapshot;
hangsynth31/health52/push115/stocksess3 landed-cleaned);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table), EXCEPT fd10/drivers2/
pack10 use TMPRECLAIM1/TMPIMAGE19 guard times — now < crossing
= HOLD-not-stale (below), now past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf` (below,
never candidate); ZERO = depth≤2 size 0. All other <24h dirs
are ACTIVE-UNKNOWN, conservatively not candidates this lane.

## Delta vs TMPIMAGE19

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659 du 929689528,
`tmp/phase-drivers2` 11997 du 430722241, `tmp/phase-pack10`
5816676 du 6232587, `tmp/phase-ipa` 117808 du 117808,
`tmp/phase-muperfect` 0 du 322831 — all PRESENT-UNCHANGED.
Gone since TMPIMAGE19 (owner-cleaned/landed): nonzero
`phase-hangsynth31` 27346, zero `phase-assets31`.
New at census snapshot (all briefed ACTIVE): nonzero
`phase-release28` 7529, `phase-status36` 6854,
`phase-assets32` 3853.
Phase dirs excl. own 27 -> 28 (+1 net).
Depth≤2 nonzero total 7642486 -> 7633376 (-9110).
Arithmetic: 7633376-7642486=-9110
Arithmetic: 3853+7529+6854=18236
Arithmetic: 18236-27346=-9110
Arithmetic: 28-27=1
Arithmetic: 7-5=2
Arithmetic: 21-22=-1
DU nonzero total 1366789510 -> 1366780400 (-9110). All-phase du
total 1367112341 -> 1367103231 (-9110). Zero count 22 -> 21
(depth≤2; gone zero assets31; gone nonzero hangsynth31, new
nonzero release28/status36/assets32). FD10/drivers2 du >>
depth2 from deep trees below depth2. Churn during census
minutes is volatile — snapshot only.
Arithmetic: 1366780400-1366789510=-9110
Arithmetic: 1367103231-1367112341=-9110
Arithmetic: -27346+18236=-9110

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 02:45:44.

| Dir | du -sb B | Depth≤2 B | Files | Deep | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 27643 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 17.681h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 941 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 19.185h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 5 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 17.685h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 0 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 7.049h) |
| tmp/phase-release28 | 7529 | 7529 | 1 | 0 | 2026-12-12T02:43:58+02:00 | 2026-12-12T02:43:58+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-status36 | 6854 | 6854 | 1 | 0 | 2026-12-12T02:44:50+02:00 | 2026-12-12T02:44:50+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-assets32 | 3853 | 3853 | 1 | 0 | 2026-12-12T02:45:03+02:00 | 2026-12-12T02:45:03+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-amssrecover | 0 | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 45 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-preinj | 0 | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 21 depth≤2, incl. 0 briefed-ACTIVE zero).
Nonzero depth≤2 total 7633376 B; nonzero `du -sb` total
1366780400 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367103231 B). Oldest dir mtime
is phase-drivers2 2026-12-11T19:05:26+02:00 (7.672h old);
every dir is <24h by both dir and newest measures, none
crosses cutoff 2026-12-11T02:45:44+02:00. All `du -sb` rc0,
no timeout/partial (DU_PARTIALS []).

## KEEPER

`tmp/stockxbl` PRESENT (isdir), `tmp/stockxbl/xbl.elf`
PRESENT, 4194304 B, mtime 2024-02-29T09:57:41+02:00
(preserved stock mtime, not activity). STOCKXBL_PRESENT True,
STOCKXBL_XBL_ELF_PRESENT True. KEEPER — LIVE build input,
NEVER a candidate, excluded from all phase-* counts/totals.

## Stale-candidate spec list (coordinator decides — NONE)

No dir meets STALE-CANDIDATE (not-active/keeper AND >24h,
with fd10/drivers2/pack10 HOLD-not-stale per guard times):
every non-active dir is <24h old by dir mtime and by newest
depth≤2 mtime (exact mtimes in table), and the three guard
dirs are HOLD (below). Spec list empty:

| Path | Size B (du / depth≤2) |
|---|---:|
| (none) | 0 |

STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0
(0 B on either measure). Nothing deleted this lane.

## Updated reclaim timing spec (no deletion — coordinator decides)

Carried from TMPIMAGE19/TMPRECLAIM1, re-timed live at probe
02:45:44 (hours-to-crossing recomputed from guard crossing
minus probe; live newest+24h computed from live newest mtime).
Guard trio byte-identical + dir-mtime-identical + depth≤2-
identical + newest-identical to TMPIMAGE19 tokens
(untouched=True in census log); probe is BEFORE every
crossing, so verdict is HOLD, not STALE-SPEC, reclaimable
now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 17.681 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 19.185 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 17.685 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T02:45:44+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 17.681h), before
2026-12-12T21:56:52+02:00 (drivers2, 19.185h), and before
2026-12-12T20:26:51+02:00 (pack10, 17.685h). Live depth≤2
newest+24h for fd10 is 2026-12-12T20:26:13+02:00 (24s before
guard crossing, from a deeper newest file at TMPRECLAIM1);
drivers2/pack10 live crossings equal guard crossings. If a
future probe is past a crossing AND du/depth2/dir-mtime/
newest unchanged (untouched), that dir becomes STALE-SPEC
with guard sizes above (fd10 929689528, drivers2 430722241,
pack10 6232587, conditional total 1366644356); if touched,
re-time from new newest mtime.

Timing spec: re-census AFTER each crossing above before any
deletion decision. At execution all guards must pass or
verdict reverts to HOLD: G1 re-run `du -sb` == token size
(929689528 / 430722241 / 6232587); G2 now ≥ crossing AND
newest mtime unchanged (re-walk depth≤4-ish, TMPRECLAIM1
newest files); G3 recheck audits/logs <1h — stem still
matches no active lane (briefed set then-current, not
hangsynth31/health52/release28/push115/status36/stocksess3/
assets32 unless superseded explicitly); G4 path ≠ tmp/stockxbl
and tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(drivers2 dir 19:05:26 but guard newest 21:56:52, ipa 19:42:46,
touch 19:50:13, then fd10/pack10 20:26, checkfix 20:39,
winhostspec 21:20) — re-census then.

## Harness / seed / cleanup

`scripts/test-tmpimage20.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 21 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7633376,
NONZERO_TOTAL_BYTES_DU 1366780400, ALL_PHASE_DU_TOTAL 1367103231,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 17.681/19.185/17.685, HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, ACTIVE dirname tokens tmp/phase-hangsynth31
tmp/phase-health52 tmp/phase-release28 tmp/phase-push115
tmp/phase-status36 tmp/phase-stocksess3 tmp/phase-assets32
tmp/phase-tmpimage20 tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-muperfect
tmp/phase-assets31 tmp/phase-release28 tmp/phase-status36
tmp/phase-assets32 tmp/stockxbl/xbl.elf, delta arithmetic
7633376-7642486=-9110, 18236-27346=-9110, 28-27=1,
1366780400-1366789510=-9110, 1367103231-1367112341=-9110,
8785829888, 8794296320, 8794882048, 8406749184, REPORT ONLY);
live assert (`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage20-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage20/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage20-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage20-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage20-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage20-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage20.py`,
`logs/phase-tmpimage20-*.log`.
