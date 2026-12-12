# TMPIMAGE55 audit — `tmp/phase-*` census #55 (REPORT ONLY)

Lane TMPIMAGE55. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage55/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage55-*.log`. Harness:
`scripts/test-tmpimage55.py`.

Sources read: `TMPIMAGE54-AUDIT.md` (28 dirs excl. own, 5 nonzero
7617223 B depth≤2 / 1366764247 B du at its snapshot, 23 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 16.445h /
drivers2 17.949h / pack10 16.449h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS62-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below,
logs 3, scratch PRESENT; carried DF_FREE tokens from
TMPIMAGE54 probe 8503881728, TMPIMAGE53 probe 8511963136,
TMPIMAGE52 probe 8513777664, TMPIMAGE51 probe 8518135808,
TMPIMAGE50 probe 8523534336),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage55-census.log` (probe
2026-12-12T04:01:40+02:00, cutoff 2026-12-11T04:01:40+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
hangsynth50 audit ABSENT logs 1 scratch PRESENT;
release49 audit PRESENT 35223 logs 1 scratch PRESENT;
status58 audit PRESENT 50418 logs 1 scratch PRESENT;
assets62 audit ABSENT logs 3 scratch PRESENT;
stockready6 audit ABSENT logs 0 scratch ABSENT;
health77 audit PRESENT 15879 logs 18 scratch ABSENT;
push146 audit ABSENT logs 0 scratch PRESENT;
tmpimage55 audit ABSENT logs 1 scratch PRESENT;
tmpimage54 audit PRESENT 17747 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-hangsynth50 phase-release49 phase-status58
phase-assets62 phase-stockready6 phase-health77 phase-push146
phase-tmpimage55.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
5 of 7 briefed excl. own (hangsynth50 2133 ACTIVE,
release49 zero ACTIVE, status58 9582 ACTIVE,
assets62 2668 ACTIVE, push146 zero ACTIVE; stockready6/
health77 no dir at snapshot;
audits present for release49/status58/health77/tmpimage54,
absent for hangsynth50/assets62/stockready6/push146/tmpimage55,
as above).
Own `phase-tmpimage55` excluded from counts.
Churn TMPIMAGE54 probe (03:59:56) -> this probe (04:01:40):
`phase-assets61` 2083 B dir gone,
`phase-health77` 0 B dir gone,
`phase-push145` 0 B dir gone;
new `phase-assets62` 2668 B (ACTIVE briefed),
`phase-hangsynth50` 2133 B (ACTIVE briefed),
`phase-health78` 0 B (not briefed ACTIVE),
`phase-push146` 0 B (ACTIVE briefed),
`phase-release49` 0 B (ACTIVE briefed),
`phase-status58` 9582 B (ACTIVE briefed).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8500531200 at probe
(census log). TMPIMAGE54 probe token 8503881728, TMPIMAGE53
probe token 8511963136, TMPIMAGE52 probe token 8513777664,
TMPIMAGE51 probe token 8518135808, TMPIMAGE50 probe token
8523534336 carried here in arithmetic.
Arithmetic: 8500531200-8503881728=-3350528
Arithmetic: 8500531200-8511963136=-11431936
Arithmetic: 8500531200-8513777664=-13246464
Arithmetic: 8500531200-8518135808=-17604608
Arithmetic: 8500531200-8523534336=-23003136
Arithmetic: 8500531200-8529780736=-29249536
Live free below TMPIMAGE54 probe by 3350528 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8500531200 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7629523
- NONZERO_TOTAL_BYTES_DU 1366776547
- ALL_PHASE_DU_TOTAL 1367099378
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-54 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage55` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (hangsynth50/release49/status58/
assets62/stockready6/health77/push146 + own — present as dir
at snapshot: hangsynth50 2133 ACTIVE, release49 zero ACTIVE,
status58 9582 ACTIVE, assets62 2668 ACTIVE, push146 zero ACTIVE);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — now < crossing =
HOLD-not-stale (below), now past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa and phase-health78, not briefed
ACTIVE this lane).

## Delta vs TMPIMAGE54

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged;
drivers2 depth≤2 newest this lane 21:56:52 equals guard newest,
see timing spec).
Gone vs TMPIMAGE54 snapshot: `tmp/phase-assets61` 2083,
`tmp/phase-health77` 0, `tmp/phase-push145` 0.
New at census snapshot: `phase-assets62` 2668 (ACTIVE briefed),
`phase-hangsynth50` 2133 (ACTIVE briefed),
`phase-health78` 0 (not briefed ACTIVE),
`phase-push146` 0 (ACTIVE briefed),
`phase-release49` 0 (ACTIVE briefed),
`phase-status58` 9582 (ACTIVE briefed);
Phase dirs excl. own 28 -> 31 (3 net: +6 new -3 gone).
Depth≤2 nonzero total 7617223 -> 7629523 (+12300; new assets62
+2668 + hangsynth50 +2133 + health78 +0 + push146 +0 +
release49 +0 + status58 +9582, gone assets61 +2083 +
health77 +0 + push145 +0,
net +12300).
Arithmetic: 7629523-7617223=12300
Arithmetic: 1366776547-1366764247=12300
Arithmetic: 1367099378-1367087078=12300
Arithmetic: 31-28=3
Arithmetic: 7-5=2
Arithmetic: 24-23=1
Arithmetic: 2668+2133+9582-2083=12300
Arithmetic: 2668+2133+11997+1668659+117808+5816676+9582=7629523
Arithmetic: 2668+2133+430722241+929689528+117808+6232587+9582=1366776547
Arithmetic: 1366776547+322831=1367099378
DU nonzero total 1366764247 -> 1366776547 (+12300). All-phase du
total 1367087078 -> 1367099378 (+12300). Zero count 23 -> 24
(depth≤2; assets61 nonzero gone, health77+push145 zero gone, assets62+hangsynth50+status58 nonzero new, health78+push146+release49 zero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:01:40. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets62 | 2668 | 2668 | 1 | 2026-12-12T04:01:04+02:00 | 2026-12-12T04:01:04+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.920h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.416h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth50 | 2133 | 2133 | 1 | 2026-12-12T04:00:48+02:00 | 2026-12-12T04:00:48+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-health78 | 0 | 0 | 0 | 2026-12-12T04:01:33+02:00 | 2026-12-12T04:01:33+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 8.315h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.420h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push146 | 0 | 0 | 0 | 2026-12-12T04:01:22+02:00 | 2026-12-12T04:01:22+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-release49 | 0 | 0 | 0 | 2026-12-12T04:00:47+02:00 | 2026-12-12T04:00:47+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status58 | 9582 | 9582 | 1 | 2026-12-12T04:00:19+02:00 | 2026-12-12T04:00:19+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
hangsynth50/release49/status58/assets62/push146 at snapshot).
Nonzero depth≤2 total 7629523 B; nonzero `du -sb` total
1366776547 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367099378 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (8.315h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00, depth≤2 newest
21:56:52 (guard newest); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:01:40+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE54/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:01:40 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE54 tokens
(untouched vs TMPIMAGE54); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 16.416 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.920 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.420 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:01:40+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.416h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.920h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.420h). Live depth≤2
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
hangsynth50/release49/status58/assets62/stockready6/
health77/push146/tmpimage55 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE54 hours 16.445/17.949/16.449 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage55.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7629523,
NONZERO_TOTAL_BYTES_DU 1366776547, ALL_PHASE_DU_TOTAL 1367099378,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.416/17.920/16.420,
prior 16.445/17.949/16.449,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-hangsynth50
tmp/phase-release49 tmp/phase-status58
tmp/phase-assets62 tmp/phase-stockready6
tmp/phase-health77 tmp/phase-push146 tmp/phase-tmpimage55
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-assets61
tmp/phase-health77 tmp/phase-push145
tmp/phase-assets62 tmp/phase-hangsynth50 tmp/phase-health78
tmp/phase-status58 tmp/phase-release49 tmp/phase-push146
tmp/phase-tmpimage54
tmp/stockxbl/xbl.elf,
delta arithmetic 7629523-7617223=12300,
1366776547-1366764247=12300, 1367099378-1367087078=12300,
31-28=3, 7-5=2, 24-23=1, 8500531200, 8503881728, 8511963136, 8513777664, 8518135808, 8523534336, 8529780736,
35223, 50418, 15879, 17747, 2668, 2083, 2133, 9582,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage55-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage55/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage55-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage55-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage55-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage55-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage55.py`,
`logs/phase-tmpimage55-*.log`.
