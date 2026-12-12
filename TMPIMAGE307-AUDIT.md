# TMPIMAGE307 audit — `tmp/phase-*` census #307 (REPORT ONLY)
Lane TMPIMAGE307. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage307/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage307-*.log`.
Harness: `scripts/test-tmpimage307.py`.
Sources read: `TMPIMAGE306-AUDIT.md` (31 dirs excl. own scan, 6 nonzero
7623183 B depth≤2 / 1366770207 B du, 25 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.299h /
drivers2 8.803h / pack10 7.303h remaining then at
2026-12-12T13:08:42+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B),
`ASSETS290-AUDIT.md` sibling snapshot-or-absent: PRESENT 27257 B at probe below (logs 10, scratch False).
Primary evidence: `logs/phase-tmpimage307-census.log` (probe
  2026-12-12T13:10:01+02:00, cutoff 2026-12-11T13:10:01+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status218 audit PRESENT 58340 logs 2 scratch False;
release269 audit ABSENT logs 0 scratch False;
hangsynth204 audit ABSENT logs 6 scratch False;
shafix104 audit PRESENT 4741 logs 7 scratch False;
assets290 audit PRESENT 27257 logs 10 scratch False;
stocksess57 audit PRESENT 15415 logs 6 scratch False;
push316 audit PRESENT 4577 logs 10 scratch False;
tmpimage307 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status218 phase-release269 phase-hangsynth204 phase-shafix104 phase-assets290 phase-stocksess57 phase-push316 phase-tmpimage307.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
0 of 7 briefed slots excl. own (phase-status218, phase-release269, phase-hangsynth204, phase-shafix104, phase-assets290, phase-stocksess57, phase-push316 no dir at snapshot).
Own `phase-tmpimage307` excluded from counts.
Churn TMPIMAGE306 probe (2026-12-12T13:08:42+02:00) -> this probe scan (2026-12-12T13:10:01+02:00):
`phase-assets290` 3214, `phase-health278` 0, `phase-push316` 4829, `phase-release268` 0, `phase-stocksess57` 0 dirs gone vs TMPIMAGE306 census scan;
`phase-hangsynth205` new nonzero 1973 at census snapshot scan vs TMPIMAGE306 census scan;
no survivor size changes (guard trio + ipa + muperfect unchanged);
ASSETS290 audit PRESENT 27257 at probe (logs 10, scratch False); sibling snapshot recorded.
End churn in census log: none (27 -> 27 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 27 -> 27 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6367358976 at probe
 (census log). TMPIMAGE306 probe token 6390804480.
DF_FREE_END 6367010816 at census end.
Arithmetic: 7617113-7623183=-6070
Arithmetic: 1366764137-1366770207=-6070
Arithmetic: 1367086968-1367093038=-6070
Arithmetic: 27-31=-4
Arithmetic: 5-6=-1
Arithmetic: 22-25=-3
Arithmetic: 3214+4829=8043
Arithmetic: 1973-8043=-6070
Arithmetic: 3214+4829+1973=10016
Arithmetic: 10016-8043=1973
Arithmetic: 11997+1668659+1973+117808+5816676=7617113
Arithmetic: 430722241+929689528+1973+117808+6232587=1366764137
Arithmetic: 1366764137+322831=1367086968
Arithmetic: 7623183-6070=7617113
Arithmetic: 1366770207-6070=1366764137
Arithmetic: 1367093038-6070=1367086968
Arithmetic: 22+5=27
Arithmetic: 117808+1973=119781
Arithmetic: 7617113-7497332=119781
Arithmetic: 1366764137-1366644356=119781
Arithmetic: 1366644356+119781=1366764137
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6367358976-6390804480=-23445504
Arithmetic: 6367010816-6367358976=-348160
Arithmetic: 6367010816-6378074112=-11063296
Arithmetic: 6367358976-6378074112=-10715136
Arithmetic: 7.299-7.277=0.022
Arithmetic: 8.803-8.781=0.022
Arithmetic: 7.303-7.281=0.022
Live free vs TMPIMAGE306 probe by -23445504 B; DF volatile (-348160 B live->end in census seconds, sibling activity, no
per-lane attribution), re-measure live before any build. Notable:
6367358976 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 27
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7617113
- NONZERO_TOTAL_BYTES_DU 1366764137
- ALL_PHASE_DU_TOTAL 1367086968
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6367358976
- DF_FREE_END 6367010816

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-306 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage307` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status218/release269/hangsynth204/shafix104/assets290/stocksess57/push316 + own — tmp/phase-status218 tmp/phase-release269 tmp/phase-hangsynth204 tmp/phase-shafix104 tmp/phase-assets290 tmp/phase-stocksess57 tmp/phase-push316 tmp/phase-tmpimage307 — 0 of 7 briefed present at snapshot scan: none);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-hangsynth205, present live but not in briefed set).

Derived ACTIVE live at probe: status218 audit PRESENT 58340 logs 2 scratch False; release269 audit ABSENT logs 0 scratch False; hangsynth204 audit ABSENT logs 6 scratch False; shafix104 audit PRESENT 4741 logs 7 scratch False; assets290 audit PRESENT 27257 logs 10 scratch False; stocksess57 audit PRESENT 15415 logs 6 scratch False; push316 audit PRESENT 4577 logs 10 scratch False; tmpimage307 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE306

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE306:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 2026-12-11T23:00:03+02:00. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-hangsynth205` (1973 nonzero). Gone vs TMPIMAGE306 census scan: `phase-assets290` (3214 nonzero), `phase-health278` (0 zero), `phase-push316` (4829 nonzero), `phase-release268` (0 zero), `phase-stocksess57` (0 zero). No survivor changes.
Phase dirs excl. own 31 -> 27 (-4; +1 new -5 gone = -4; scan snapshot 27, census end 27).
Depth≤2 nonzero total 7623183 -> 7617113 (-6070; new nonzero dirs 1973, survivor gain 0, gone nonzero 8043, net nonzero 5 (6 -> 5), net zero 22 (25 -> 22), guard/ipa/muperfect delta 0).
DU nonzero total 1366770207 -> 1366764137 (-6070). All-phase du
total 1367093038 -> 1367086968 (-6070). Zero count 25 -> 22
(depth≤2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS290 audit PRESENT 27257 at probe (logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE306 audit PRESENT (see prior census). status218 audit PRESENT 58340 logs 2 scratch False; release269 audit ABSENT logs 0 scratch False; hangsynth204 audit ABSENT logs 6 scratch False; shafix104 audit PRESENT 4741 logs 7 scratch False; assets290 audit PRESENT 27257 logs 10 scratch False; stocksess57 audit PRESENT 15415 logs 6 scratch False; push316 audit PRESENT 4577 logs 10 scratch False; tmpimage307 audit ABSENT logs 1 scratch True.
Endprobe churn -4 (31 -> 27).
Briefed-ACTIVE absent dirs at scan: tmp/phase-status218, tmp/phase-release269, tmp/phase-hangsynth204, tmp/phase-shafix104, tmp/phase-assets290, tmp/phase-stocksess57, tmp/phase-push316 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: none.
Briefed set change vs TMPIMAGE306: status218 retained, release269 replaces release267, hangsynth204 retained, shafix104 replaces health278, assets290 retained, stocksess57 replaces stockready58, push316 retained, tmpimage307 replaces tmpimage306.
Guard trio fd10/drivers2/pack10 remaining then 7.299/8.803/7.303 at TMPIMAGE306 probe -> now 7.277/8.781/7.281 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T13:10:01+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.899h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.967h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.268h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.515h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.204h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 8.781h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.277h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.174h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.173h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.173h) |
| tmp/phase-hangsynth205 | 1973 | 1973 | 1 | 2026-12-12T13:09:57+02:00 | 2026-12-12T13:09:57+02:00 | ACTIVE-UNKNOWN nonzero (<24h, 0.001h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.172h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 17.454h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.167h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.168h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 14.166h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.281h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.820h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.718h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.118h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.118h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.118h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.117h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 17.330h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.718h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.818h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.128h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status218, tmp/phase-release269, tmp/phase-hangsynth204, tmp/phase-shafix104, tmp/phase-assets290, tmp/phase-stocksess57, tmp/phase-push316 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: none.
Endprobe churn: scan 27 -> census end 27 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS290 sibling audit PRESENT 27257 at probe (logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 27 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
0 of 7 briefed slots excl. own at snapshot scan; census end 27 excl. own).
Nonzero depth≤2 total 7617113 B; nonzero `du -sb` total
1366764137 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367086968 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (18.076h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (17.454h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(15.219h old); touch newest 2026-12-11T19:50:13+02:00 (17.330h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T13:10:01+02:00. All `du -sb` rc0, no
timeout/partial (DU_PARTIALS [] in census log).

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
(0 B on either measure
). Nothing deleted this lane.

## Updated reclaim timing spec (no deletion — coordinator decides)

Carried from TMPIMAGE306/TMPIMAGE305/TMPRECLAIM1, re-timed live
at probe 2026-12-12T13:10:01+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE306 tokens
(untouched vs TMPIMAGE306); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.277 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 8.781 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.281 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T13:10:01+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.277h remaining),
2026-12-12T21:56:52+02:00 (drivers2, 8.781h remaining),
2026-12-12T20:26:51+02:00 (pack10, 7.281h remaining).
Live depth≤2
newest+24h for fd10 is 2026-12-12T20:26:13+02:00 (24s before
guard crossing); drivers2 live depth≤2 newest+24h
(incl. depth2 `.git` dir mtime) 2026-12-12T21:56:52+02:00
equals guard crossing; pack10 live crossing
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
status218/release269/hangsynth204/shafix104/assets290/stocksess57/push316/tmpimage307 unless superseded explicitly); G4 path ≠ tmp/stockxbl
and tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.
Token: reclaim-after-crossings+G1..G6

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(ipa 2026-12-12T19:42:46+02:00, touch 2026-12-12T19:50:13+02:00, then fd10 guard 2026-12-12T20:26:37+02:00,
pack10 guard 2026-12-12T20:26:51+02:00, checkfix 2026-12-12T20:39:06+02:00, winhostspec 2026-12-12T21:20:57+02:00, drivers2 guard 2026-12-12T21:56:52+02:00) —
re-census then. Prior TMPIMAGE306 hours 7.299/8.803/7.303 at its probe, TMPIMAGE305 hours 7.323/8.827/7.327 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage307.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 27, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7617113,
NONZERO_TOTAL_BYTES_DU 1366764137, ALL_PHASE_DU_TOTAL 1367086968,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.277/8.781/7.281,
prior 7.299/8.803/7.303,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status218
tmp/phase-release269 tmp/phase-hangsynth204
tmp/phase-shafix104 tmp/phase-assets290
tmp/phase-stocksess57 tmp/phase-push316
tmp/phase-tmpimage307
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7617113-7623183=-6070,
delta arithmetic 1366764137-1366770207=-6070,
delta arithmetic 1367086968-1367093038=-6070,
delta arithmetic 27-31=-4,
delta arithmetic 22+5=27,
6367358976, 6390804480,
-23445504,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage307-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage307/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage307-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage307-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage307-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage307-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage307.py`,
`logs/phase-tmpimage307-*.log`.
