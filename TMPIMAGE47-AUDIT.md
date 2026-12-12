# TMPIMAGE47 audit — `tmp/phase-*` census #47 (REPORT ONLY)

Lane TMPIMAGE47. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage47/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage47-*.log`. Harness:
`scripts/test-tmpimage47.py`.

Sources read: `TMPIMAGE46-AUDIT.md` (28 dirs excl. own, 6 nonzero
7654658 B depth≤2 / 1366801682 B du at its snapshot, 22 zero,
stale 0, stockxbl
keeper 4194304 B; HOLD trio fd10 16.704h / drivers2 18.209h /
pack10 16.708h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS54-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 19927 B,
logs 8, scratch ABSENT; carried DF_FREE tokens from TMPIMAGE46
probe 8548651008, ASSETS54 start 8525123584 / end 8547790848,
TMPIMAGE45 probe 8956813312, TMPIMAGE44 probe 8962940928,
ASSETS52 start 8961400832 / end 8960757760,
TMPIMAGE43 probe 8968187904, TMPIMAGE42 probe 8974204928),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage47-census.log` (probe
2026-12-12T03:46:20+02:00, cutoff 2026-12-11T03:46:20+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
push140 audit PRESENT 3617 logs 4 scratch ABSENT;
status52 audit PRESENT 45032 logs 5 scratch ABSENT;
pitgate4 audit PRESENT 7936 logs 3 scratch ABSENT;
hangsynth45 audit PRESENT 72409 logs 0 scratch PRESENT;
release43 audit ABSENT logs 1 scratch PRESENT;
assets54 audit PRESENT 19927 logs 8 scratch ABSENT;
tmpimage47 audit ABSENT logs 1 scratch PRESENT;
tmpimage46 audit PRESENT 17883 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-push140 phase-status52 phase-pitgate4
phase-hangsynth45 phase-release43 phase-assets54
phase-tmpimage47.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
2 of 6 briefed excl. own (hangsynth45 nonzero ACTIVE,
release43 zero ACTIVE; push140/status52/pitgate4/assets54
no dir at snapshot; audits present for
push140/status52/pitgate4/hangsynth45/assets54,
absent for release43/tmpimage47, as above).
Own `phase-tmpimage47` excluded from counts.
Churn TMPIMAGE46 probe (03:44:21) -> this probe (03:46:20):
`phase-release42` 22367 B dir gone,
`phase-assets54` 0 B dir gone;
new `phase-hangsynth45` 30987 B (ACTIVE briefed),
`phase-release43` 0 B (ACTIVE briefed) present at snapshot;
`phase-health71` 17151 -> 18348 B (+1197, newest 03:46:01,
not briefed ACTIVE this lane, ACTIVE-UNKNOWN <24h).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8544321536 at probe
(census log). TMPIMAGE46 probe token 8548651008, ASSETS54
start token 8525123584 / end token 8547790848, TMPIMAGE45
probe token 8956813312, TMPIMAGE44 probe token 8962940928,
ASSETS52 start token 8961400832 / end token 8960757760,
TMPIMAGE43 probe token 8968187904, TMPIMAGE42 probe token
8974204928 carried here in arithmetic.
Arithmetic: 8544321536-8548651008=-4329472
Arithmetic: 8544321536-8525123584=19197952
Arithmetic: 8544321536-8547790848=-3469312
Arithmetic: 8544321536-8956813312=-412491776
Arithmetic: 8544321536-8962940928=-418619392
Arithmetic: 8544321536-8961400832=-417079296
Arithmetic: 8544321536-8960757760=-416436224
Arithmetic: 8544321536-8968187904=-423866368
Arithmetic: 8544321536-8974204928=-429883392
Live free below TMPIMAGE46 probe by 4329472 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8544321536 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7664475
- NONZERO_TOTAL_BYTES_DU 1366811499
- ALL_PHASE_DU_TOTAL 1367134330
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-46 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage47` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (push140/status52/pitgate4/
hangsynth45/release43/assets54 + own — present as dir
at snapshot: hangsynth45 nonzero ACTIVE,
release43 zero ACTIVE);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — now < crossing =
HOLD-not-stale (below), now past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa and phase-health71, not briefed
ACTIVE this lane).

## Delta vs TMPIMAGE46

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged;
drivers2 depth≤2 newest this lane 21:56:52 equals guard newest,
see timing spec).
Gone vs TMPIMAGE46 snapshot: `tmp/phase-release42` 22367,
`tmp/phase-assets54` 0 (both ACTIVE at TMPIMAGE46).
New at census snapshot: `phase-hangsynth45` 30987 (ACTIVE briefed),
`phase-release43` 0 (ACTIVE briefed).
Changed: `phase-health71` 17151 -> 18348 (+1197).
Phase dirs excl. own 28 -> 28 (0 net: +2 new -2 gone).
Depth≤2 nonzero total 7654658 -> 7664475 (+9817; gone
-22367, new hangsynth45 +30987 + release43 0,
health71 +1197, net +9817).
Arithmetic: 7664475-7654658=9817
Arithmetic: 1366811499-1366801682=9817
Arithmetic: 1367134330-1367124513=9817
Arithmetic: 28-28=0
Arithmetic: 6-6=0
Arithmetic: 22-22=0
Arithmetic: -22367+30987+1197=9817
Arithmetic: 1668659+11997+5816676+117808+30987+18348=7664475
Arithmetic: 929689528+430722241+6232587+117808+30987+18348=1366811499
Arithmetic: 1366811499+322831=1367134330
DU nonzero total 1366801682 -> 1366811499 (+9817). All-phase du
total 1367124513 -> 1367134330 (+9817). Zero count 22 -> 22
(depth≤2; assets54 zero gone, release43 zero new, 1 nonzero gone,
1 nonzero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 03:46:20. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.671h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 18.175h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.675h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 8.059h) |
| tmp/phase-hangsynth45 | 30987 | 30987 | 1 | 2026-12-12T03:46:13+02:00 | 2026-12-12T03:46:13+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-health71 | 18348 | 18348 | 2 | 2026-12-12T03:42:56+02:00 | 2026-12-12T03:46:01+02:00 | ACTIVE-UNKNOWN (<24h, 0.005h) |
| tmp/phase-release43 | 0 | 0 | 0 | 2026-12-12T03:45:58+02:00 | 2026-12-12T03:45:58+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
hangsynth45/release43 at snapshot).
Nonzero depth≤2 total 7664475 B; nonzero `du -sb` total
1366811499 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367134330 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (8.059h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00, depth≤2 newest
21:56:52 (guard newest); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T03:46:20+02:00. All `du -sb` rc0, no
timeout/partial (DU_PARTIALS []).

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

Carried from TMPIMAGE46/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 03:46:20 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE46 tokens
(untouched vs TMPIMAGE46); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 16.671 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 18.175 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.675 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T03:46:20+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.671h), before
2026-12-12T21:56:52+02:00 (drivers2, 18.175h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.675h). Live depth≤2
newest+24h for fd10 is 2026-12-12T20:26:13+02:00 (24s before
guard crossing); drivers2 live depth≤2 newest+24h
2026-12-12T21:56:52+02:00 equals guard crossing (guard newest
21:56:52 now also seen at depth≤2); pack10 live crossing
equals guard crossing. If a future probe is past a crossing
AND du/depth2/dir-mtime/newest unchanged (untouched), that dir
becomes STALE-SPEC with guard sizes above (fd10 929689528,
drivers2 430722241, pack10 6232587, conditional total
1366644356); if touched, re-time from new newest mtime.

Timing spec: re-census AFTER each crossing above before any
deletion decision. At execution all guards must pass or
verdict reverts to HOLD: G1 re-run `du -sb` == token size
(929689528 / 430722241 / 6232587); G2 now ≥ crossing AND
newest mtime unchanged (re-walk depth≤4-ish, TMPRECLAIM1
newest files); G3 recheck audits/logs <1h — stem still
matches no active lane (briefed set then-current, not
push140/status52/pitgate4/hangsynth45/
release43/assets54 unless superseded explicitly); G4 path ≠ tmp/stockxbl
and tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.
Token: reclaim-after-crossings+G1..G6

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(ipa 19:42:46, touch 19:50:13, then fd10/pack10 20:26,
checkfix 20:39, winhostspec 21:20, drivers2 guard 21:56) —
re-census then. Prior TMPIMAGE46 hours 16.704/18.209/16.708 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage47.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7664475,
NONZERO_TOTAL_BYTES_DU 1366811499, ALL_PHASE_DU_TOTAL 1367134330,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.671/18.175/16.675, prior 16.704/18.209/16.708,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-push140
tmp/phase-status52 tmp/phase-pitgate4 tmp/phase-hangsynth45
tmp/phase-release43 tmp/phase-assets54 tmp/phase-tmpimage47
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-release42
tmp/phase-tmpimage46 tmp/stockxbl/xbl.elf,
delta arithmetic 7664475-7654658=9817,
1366811499-1366801682=9817, 1367134330-1367124513=9817,
28-28=0, 6-6=0, 22-22=0, 8544321536, 8548651008, 8525123584,
8547790848, 8956813312, 8962940928, 8961400832, 8960757760,
8968187904, 8974204928,
3617, 45032, 7936, 72409, 19927, 17883, 22367, 30987, 18348, 17151,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage47-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage47/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage47-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage47-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage47-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage47-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage47.py`,
`logs/phase-tmpimage47-*.log`.
