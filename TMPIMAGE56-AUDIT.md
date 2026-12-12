# TMPIMAGE56 audit — `tmp/phase-*` census #56 (REPORT ONLY)

Lane TMPIMAGE56. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage56/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage56-*.log`. Harness:
`scripts/test-tmpimage56.py`.

Sources read: `TMPIMAGE55-AUDIT.md` (31 dirs excl. own, 7 nonzero
7629523 B depth≤2 / 1366776547 B du at its snapshot, 24 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 16.416h /
drivers2 17.920h / pack10 16.420h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS63-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below,
logs 3, scratch PRESENT; carried DF_FREE tokens from
TMPIMAGE55 probe 8500531200, TMPIMAGE54 probe 8503881728,
TMPIMAGE53 probe 8511963136, TMPIMAGE52 probe 8513777664,
TMPIMAGE51 probe 8518135808, TMPIMAGE50 probe 8523534336),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage56-census.log` (probe
2026-12-12T04:03:44+02:00, cutoff 2026-12-11T04:03:44+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
hangsynth50 audit ABSENT logs 3 scratch PRESENT;
release50 audit PRESENT 35128 logs 1 scratch PRESENT;
status59 audit ABSENT logs 2 scratch PRESENT;
push147 audit PRESENT 3831 logs 4 scratch ABSENT;
stocksess7 audit PRESENT 10247 logs 0 scratch ABSENT;
assets63 audit ABSENT logs 3 scratch PRESENT;
shafix56 audit ABSENT logs 2 scratch PRESENT;
tmpimage56 audit ABSENT logs 1 scratch PRESENT;
tmpimage55 audit PRESENT 18706 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-hangsynth50 phase-release50 phase-status59
phase-push147 phase-stocksess7 phase-assets63 phase-shafix56
phase-tmpimage56.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
5 of 7 briefed excl. own (hangsynth50 40504 ACTIVE,
release50 zero ACTIVE, status59 5505 ACTIVE,
assets63 2202 ACTIVE, shafix56 35991 ACTIVE; push147/
stocksess7 no dir at snapshot;
audits present for release50/push147/stocksess7/tmpimage55,
absent for hangsynth50/status59/assets63/shafix56/tmpimage56,
as above).
Own `phase-tmpimage56` excluded from counts.
Churn TMPIMAGE55 probe (04:01:40) -> this probe (04:03:44):
`phase-assets62` 2668 B dir gone,
`phase-health78` 0 B dir gone,
`phase-push146` 0 B dir gone,
`phase-release49` 0 B dir gone,
`phase-status58` 9582 B dir gone;
new `phase-assets63` 2202 B (ACTIVE briefed),
`phase-release50` 0 B (ACTIVE briefed),
`phase-shafix56` 35991 B (ACTIVE briefed),
`phase-status59` 5505 B (ACTIVE briefed);
`phase-hangsynth50` 2133 -> 40504 B (ACTIVE briefed, grown).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8495206400 at probe
(census log). TMPIMAGE55 probe token 8500531200, TMPIMAGE54
probe token 8503881728, TMPIMAGE53 probe token 8511963136,
TMPIMAGE52 probe token 8513777664, TMPIMAGE51 probe token
8518135808, TMPIMAGE50 probe token 8523534336 carried here
in arithmetic.
Arithmetic: 8495206400-8500531200=-5324800
Arithmetic: 8495206400-8503881728=-8675328
Arithmetic: 8495206400-8511963136=-16756736
Arithmetic: 8495206400-8513777664=-18571264
Arithmetic: 8495206400-8518135808=-22929408
Arithmetic: 8495206400-8523534336=-28327936
Arithmetic: 8495206400-8529780736=-34574336
Live free below TMPIMAGE55 probe by 5324800 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8495206400 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 8
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7699342
- NONZERO_TOTAL_BYTES_DU 1366846366
- ALL_PHASE_DU_TOTAL 1367169197
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-55 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage56` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (hangsynth50/release50/status59/
push147/stocksess7/assets63/shafix56 + own — present as dir
at snapshot: hangsynth50 40504 ACTIVE, release50 zero ACTIVE,
status59 5505 ACTIVE, assets63 2202 ACTIVE, shafix56 35991 ACTIVE);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — now < crossing =
HOLD-not-stale (below), now past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane).

## Delta vs TMPIMAGE55

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged;
drivers2 depth≤2 newest this lane 21:56:52 equals guard newest,
see timing spec).
Gone vs TMPIMAGE55 snapshot: `tmp/phase-assets62` 2668,
`tmp/phase-health78` 0, `tmp/phase-push146` 0,
`tmp/phase-release49` 0, `tmp/phase-status58` 9582.
New at census snapshot: `phase-assets63` 2202 (ACTIVE briefed),
`phase-release50` 0 (ACTIVE briefed),
`phase-shafix56` 35991 (ACTIVE briefed),
`phase-status59` 5505 (ACTIVE briefed);
`phase-hangsynth50` 2133 -> 40504 (ACTIVE briefed, grown);
Phase dirs excl. own 31 -> 30 (1 net: +4 new -5 gone).
Depth≤2 nonzero total 7629523 -> 7699342 (+69819; new assets63
+2202 + release50 +0 + shafix56 +35991 + status59 +5505,
gone assets62 -2668 + health78 -0 + push146 -0 +
release49 -0 + status58 -9582, hangsynth50 grown +38371,
net +69819).
Arithmetic: 7699342-7629523=69819
Arithmetic: 1366846366-1366776547=69819
Arithmetic: 1367169197-1367099378=69819
Arithmetic: 30-31=-1
Arithmetic: 8-7=1
Arithmetic: 22-24=-2
Arithmetic: 2202+35991+5505-2668-9582+38371=69819
Arithmetic: 2202+40504+11997+1668659+117808+5816676+35991+5505=7699342
Arithmetic: 2202+40504+430722241+929689528+117808+6232587+35991+5505=1366846366
Arithmetic: 1366846366+322831=1367169197
DU nonzero total 1366776547 -> 1366846366 (+69819). All-phase du
total 1367099378 -> 1367169197 (+69819). Zero count 24 -> 22
(depth≤2; assets62+status58 nonzero gone, health78+push146+release49 zero gone, assets63+shafix56+status59 nonzero new, release50 zero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:03:44. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets63 | 2202 | 2202 | 1 | 2026-12-12T04:03:02+02:00 | 2026-12-12T04:03:02+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.886h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.381h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth50 | 40504 | 40504 | 2 | 2026-12-12T04:03:43+02:00 | 2026-12-12T04:03:43+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 8.349h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.385h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-release50 | 0 | 0 | 0 | 2026-12-12T04:02:31+02:00 | 2026-12-12T04:02:31+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-shafix56 | 35991 | 35991 | 2 | 2026-12-12T04:03:44+02:00 | 2026-12-12T04:03:44+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status59 | 5505 | 5505 | 1 | 2026-12-12T04:02:36+02:00 | 2026-12-12T04:02:36+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
hangsynth50/release50/status59/assets63/shafix56 at snapshot).
Nonzero depth≤2 total 7699342 B; nonzero `du -sb` total
1366846366 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367169197 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (8.349h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00, depth≤2 newest
21:56:52 (guard newest); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:03:44+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE55/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:03:44 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE55 tokens
(untouched vs TMPIMAGE55); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 16.381 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.886 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.385 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:03:44+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.381h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.886h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.385h). Live depth≤2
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
hangsynth50/release50/status59/push147/stocksess7/
assets63/shafix56/tmpimage56 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE55 hours 16.416/17.920/16.420 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage56.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7699342,
NONZERO_TOTAL_BYTES_DU 1366846366, ALL_PHASE_DU_TOTAL 1367169197,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.381/17.886/16.385,
prior 16.416/17.920/16.420,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-hangsynth50
tmp/phase-release50 tmp/phase-status59
tmp/phase-push147 tmp/phase-stocksess7
tmp/phase-assets63 tmp/phase-shafix56 tmp/phase-tmpimage56
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-assets62
tmp/phase-status58 tmp/phase-health78 tmp/phase-push146
tmp/phase-release49 tmp/phase-hangsynth50
tmp/phase-tmpimage55
tmp/stockxbl/xbl.elf,
delta arithmetic 7699342-7629523=69819,
1366846366-1366776547=69819, 1367169197-1367099378=69819,
30-31=-1, 8-7=1, 22-24=-2, 8495206400, 8500531200, 8503881728, 8511963136, 8513777664, 8518135808, 8523534336, 8529780736,
35128, 3831, 10247, 18706, 2202, 2668, 40504, 2133, 5505, 9582, 35991,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage56-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage56/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage56-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage56-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage56-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage56-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage56.py`,
`logs/phase-tmpimage56-*.log`.
