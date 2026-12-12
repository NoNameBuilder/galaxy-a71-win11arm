# TMPIMAGE50 audit — `tmp/phase-*` census #50 (REPORT ONLY)

Lane TMPIMAGE50. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage50/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage50-*.log`. Harness:
`scripts/test-tmpimage50.py`.

Sources read: `TMPIMAGE49-AUDIT.md` (27 dirs excl. own, 4 nonzero
7615140 B depth≤2 / 1366762164 B du at its snapshot, 23 zero,
stale 0, stockxbl
keeper 4194304 B; HOLD trio fd10 16.595h / drivers2 18.100h /
pack10 16.599h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS57-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 18085 B,
logs 3, scratch PRESENT; carried DF_FREE tokens from TMPIMAGE49
probe 8529780736, TMPIMAGE48 probe 8536588288,
ASSETS56 start token 8537591808 / end token 8535408640,
TMPIMAGE47 probe token 8544321536, ASSETS55 start token
8545660928 / end token 8543604736, TMPIMAGE46 probe token
8548651008, ASSETS54 start token 8525123584 /
end token 8547790848, TMPIMAGE45 probe token 8956813312,
TMPIMAGE44 probe token 8962940928, ASSETS52 start token
8961400832 / end token 8960757760, TMPIMAGE43 probe token
8968187904, TMPIMAGE42 probe token 8974204928),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage50-census.log` (probe
2026-12-12T03:52:25+02:00, cutoff 2026-12-11T03:52:25+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
push142 audit ABSENT logs 0 scratch PRESENT;
status54 audit PRESENT 50870 logs 2 scratch ABSENT;
release46 audit ABSENT logs 1 scratch ABSENT;
hangsynth47 audit ABSENT logs 0 scratch PRESENT;
assets57 audit PRESENT 18085 logs 3 scratch PRESENT;
stockready5 audit PRESENT 7041 logs 4 scratch ABSENT;
health75 audit ABSENT logs 14 scratch PRESENT;
tmpimage50 audit ABSENT logs 1 scratch PRESENT;
tmpimage49 audit PRESENT 18350 logs 6 scratch ABSENT;
health74 audit PRESENT 14866 logs 18 scratch ABSENT;
release45 audit PRESENT 35068 logs 6 scratch ABSENT;
status53 audit PRESENT 47010 logs 5 scratch ABSENT;
push141 audit PRESENT 3766 logs 4 scratch ABSENT;
assets56 audit PRESENT 16926 logs 8 scratch ABSENT;
phoneready6 audit PRESENT 7707 logs 6 scratch ABSENT;
hangsynth46 audit ABSENT logs 7 scratch ABSENT.
ACTIVE_NAMES phase-status54 phase-release46 phase-hangsynth47
phase-assets57 phase-stockready5 phase-push142 phase-health75
phase-tmpimage50.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
4 of 7 briefed excl. own (hangsynth47 zero ACTIVE,
assets57 13596 ACTIVE, push142 2129 ACTIVE,
health75 zero ACTIVE;
status54/release46/stockready5
no dir at snapshot; audits present for
status54/assets57/stockready5,
absent for push142/release46/hangsynth47/health75/tmpimage50, as above).
Own `phase-tmpimage50` excluded from counts.
Churn TMPIMAGE49 probe (03:50:53) -> this probe (03:52:25):
`phase-health74` 0 B dir gone,
`phase-release45` 0 B dir gone;
new `phase-assets57` 13596 B (ACTIVE briefed),
`phase-hangsynth47` 0 B (ACTIVE briefed),
`phase-health75` 0 B (ACTIVE briefed),
`phase-push142` 2129 B (ACTIVE briefed) present at snapshot.
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8523534336 at probe
(census log). TMPIMAGE49 probe token 8529780736, TMPIMAGE48
probe token 8536588288, ASSETS56 start token 8537591808 /
end token 8535408640, TMPIMAGE47 probe token 8544321536,
ASSETS55 start token 8545660928 / end token 8543604736,
TMPIMAGE46 probe token 8548651008, ASSETS54 start token
8525123584 / end token 8547790848, TMPIMAGE45 probe token
8956813312, TMPIMAGE44 probe token 8962940928,
ASSETS52 start token 8961400832 / end token 8960757760,
TMPIMAGE43 probe token 8968187904, TMPIMAGE42 probe token
8974204928 carried here in arithmetic.
Arithmetic: 8523534336-8529780736=-6246400
Arithmetic: 8523534336-8536588288=-13053952
Arithmetic: 8523534336-8537591808=-14057472
Arithmetic: 8523534336-8535408640=-11874304
Arithmetic: 8523534336-8544321536=-20787200
Arithmetic: 8523534336-8545660928=-22126592
Arithmetic: 8523534336-8543604736=-20070400
Arithmetic: 8523534336-8548651008=-25116672
Arithmetic: 8523534336-8525123584=18410752
Arithmetic: 8523534336-8547790848=-24256512
Arithmetic: 8523534336-8962940928=-439406592
Live free below TMPIMAGE49 probe by 6246400 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8523534336 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7630865
- NONZERO_TOTAL_BYTES_DU 1366777889
- ALL_PHASE_DU_TOTAL 1367100720
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-49 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage50` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status54/release46/hangsynth47/
assets57/stockready5/push142/health75 + own — present as dir
at snapshot: hangsynth47 zero ACTIVE,
assets57 13596 ACTIVE, push142 2129 ACTIVE,
health75 zero ACTIVE);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — now < crossing =
HOLD-not-stale (below), now past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed
ACTIVE this lane).

## Delta vs TMPIMAGE49

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged;
drivers2 depth≤2 newest this lane 21:56:52 equals guard newest,
see timing spec).
Gone vs TMPIMAGE49 snapshot: `tmp/phase-health74` 0,
`tmp/phase-release45` 0.
New at census snapshot: `phase-assets57` 13596 (ACTIVE briefed),
`phase-hangsynth47` 0 (ACTIVE briefed),
`phase-health75` 0 (ACTIVE briefed),
`phase-push142` 2129 (ACTIVE briefed).
Phase dirs excl. own 27 -> 29 (2 net: +4 new -2 gone).
Depth≤2 nonzero total 7615140 -> 7630865 (+15725; new assets57
+13596 + push142 +2129, gone health74 +0 + release45 +0,
net +15725).
Arithmetic: 7630865-7615140=15725
Arithmetic: 1366777889-1366762164=15725
Arithmetic: 1367100720-1367084995=15725
Arithmetic: 29-27=2
Arithmetic: 6-4=2
Arithmetic: 23-23=0
Arithmetic: 13596+2129=15725
Arithmetic: 1668659+11997+5816676+117808+13596+2129=7630865
Arithmetic: 929689528+430722241+6232587+117808+13596+2129=1366777889
Arithmetic: 1366777889+322831=1367100720
DU nonzero total 1366762164 -> 1366777889 (+15725). All-phase du
total 1367084995 -> 1367100720 (+15725). Zero count 23 -> 23
(depth≤2; health74+release45 zero gone, hangsynth47+health75 zero
new, assets57+push142 nonzero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 03:52:25. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets57 | 13596 | 13596 | 2 | 2026-12-12T03:52:08+02:00 | 2026-12-12T03:52:08+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 18.074h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.570h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth47 | 0 | 0 | 0 | 2026-12-12T03:51:49+02:00 | 2026-12-12T03:51:49+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-health75 | 0 | 0 | 0 | 2026-12-12T03:52:03+02:00 | 2026-12-12T03:52:03+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 8.161h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.574h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push142 | 2129 | 2129 | 2 | 2026-12-12T03:52:15+02:00 | 2026-12-12T03:52:15+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
hangsynth47/assets57/push142/health75 at snapshot).
Nonzero depth≤2 total 7630865 B; nonzero `du -sb` total
1366777889 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367100720 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (8.161h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00, depth≤2 newest
21:56:52 (guard newest); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T03:52:25+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE49/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 03:52:25 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE49 tokens
(untouched vs TMPIMAGE49); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 16.570 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 18.074 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.574 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T03:52:25+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.570h), before
2026-12-12T21:56:52+02:00 (drivers2, 18.074h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.574h). Live depth≤2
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
status54/release46/hangsynth47/assets57/stockready5/
push142/health75 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE49 hours 16.595/18.100/16.599 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage50.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7630865,
NONZERO_TOTAL_BYTES_DU 1366777889, ALL_PHASE_DU_TOTAL 1367100720,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.570/18.074/16.574,
prior 16.595/18.100/16.599,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status54
tmp/phase-release46 tmp/phase-hangsynth47
tmp/phase-assets57 tmp/phase-stockready5 tmp/phase-push142
tmp/phase-health75 tmp/phase-tmpimage50
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-health74
tmp/phase-release45 tmp/phase-tmpimage49 tmp/stockxbl/xbl.elf,
delta arithmetic 7630865-7615140=15725,
1366777889-1366762164=15725, 1367100720-1367084995=15725,
29-27=2, 6-4=2, 23-23=0, 8523534336, 8529780736, 8536588288, 8537591808,
8535408640, 8544321536, 8545660928,
8543604736, 8548651008, 8525123584, 8547790848,
8956813312, 8962940928, 8961400832, 8960757760,
8968187904, 8974204928,
50870, 18085, 7041, 18350, 14866, 35068, 47010, 3766, 16926, 7707, 13596, 2129,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage50-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage50/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage50-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage50-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage50-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage50-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage50.py`,
`logs/phase-tmpimage50-*.log`.
