# TMPIMAGE297 audit — `tmp/phase-*` census #297 (REPORT ONLY)
Lane TMPIMAGE297. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage297/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage297-*.log`.
Harness: `scripts/test-tmpimage297.py`.
Sources read: `TMPIMAGE296-AUDIT.md` (32 dirs excl. own scan, 7 nonzero
7621887 B depth≤2 / 1366768911 B du at that census; 25 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.609h /
drivers2 9.113h / pack10 7.613h remaining then at
2026-12-12T12:50:04+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6587600896 at TMPIMAGE296),
`ASSETS282-AUDIT.md` sibling snapshot-or-absent: ABSENT at probe below (logs 1, scratch True).
Primary evidence: `logs/phase-tmpimage297-census.log` (probe
  2026-12-12T12:51:54+02:00, cutoff 2026-12-11T12:51:54+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status213 audit ABSENT logs 1 scratch True;
release258 audit PRESENT 30155 logs 3 scratch False;
hangsynth199 audit ABSENT logs 2 scratch False;
health271 audit PRESENT 24923 logs 18 scratch True;
assets282 audit ABSENT logs 1 scratch True;
stocksess55 audit PRESENT 17762 logs 6 scratch False;
push311 audit PRESENT 4669 logs 8 scratch False;
tmpimage297 audit ABSENT logs 1 scratch True;
ACTIVE_NAMES phase-assets282 phase-hangsynth199 phase-health271 phase-push311 phase-release258 phase-status213 phase-stocksess55 phase-tmpimage297.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-assets282, phase-health271, phase-status213 present; phase-hangsynth199, phase-push311, phase-release258, phase-stocksess55 no dir at snapshot).
Own `phase-tmpimage297` excluded from counts.
Churn TMPIMAGE296 probe (2026-12-12T12:50:04+02:00) -> this probe scan (2026-12-12T12:51:54+02:00):
`phase-assets281` dir gone vs TMPIMAGE296 census scan;
`phase-hangsynth199` dir gone vs TMPIMAGE296 census scan;
`phase-push311` dir gone vs TMPIMAGE296 census scan;
`phase-release257` dir gone vs TMPIMAGE296 census scan;
`phase-status212` dir gone vs TMPIMAGE296 census scan;
`phase-assets282`, `phase-pitgate51`, `phase-push312`, `phase-status213`, dirs new at census snapshot scan vs TMPIMAGE296 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS282 audit ABSENT at probe (logs 1, scratch True); sibling snapshot recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 31 -> 31 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6560817152 at probe
 (census log). TMPIMAGE296 probe token 6587600896.
DF_FREE_END 6560813056 at census end.
Arithmetic: 7653580-7621887=31693
Arithmetic: 1366800604-1366768911=31693
Arithmetic: 1367123435-1367091742=31693
Arithmetic: 31-32=-1
Arithmetic: 8-7=1
Arithmetic: 23-25=-2
Arithmetic: 2778+11997+1668659+26960+117808+5816676+1031+7671=7653580
Arithmetic: 2778+430722241+929689528+26960+117808+6232587+1031+7671=1366800604
Arithmetic: 1366800604+322831=1367123435
Arithmetic: 1366644356+2778+26960+117808+1031+7671=1366800604
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6560817152-6587600896=-26783744
Arithmetic: 6560813056-6560817152=-4096
Arithmetic: 6560813056-6587600896=-26787840
Arithmetic: 7.609-7.578=0.031
Arithmetic: 9.113-9.083=0.030
Arithmetic: 7.613-7.582=0.031
Arithmetic: 2778+1031+7671=11480
Arithmetic: 2930+1780=4710
Arithmetic: 11480-4710=6770
Arithmetic: 26960-2037=24923
Arithmetic: 6770+24923=31693
Arithmetic: 7621887-4710+11480+24923=7653580
Arithmetic: 1366768911-4710+11480+24923=1366800604
Arithmetic: 1367091742-4710+11480+24923=1367123435
Live free vs TMPIMAGE296 probe by -26783744 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6560817152 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 8
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7653580
- NONZERO_TOTAL_BYTES_DU 1366800604
- ALL_PHASE_DU_TOTAL 1367123435
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6560817152
- DF_FREE_END 6560813056

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-296 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage297` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status213/release258/hangsynth199/health271/assets282/stocksess55/push311 + own — tmp/phase-status213 tmp/phase-release258 tmp/phase-hangsynth199 tmp/phase-health271 tmp/phase-assets282 tmp/phase-stocksess55 tmp/phase-push311 tmp/phase-tmpimage297 — 3 of 7 briefed present at snapshot scan: assets282, health271, status213);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-pitgate51, phase-push312).

Derived ACTIVE live at probe: status213 audit ABSENT logs 1 scratch True; release258 audit PRESENT 30155 logs 3 scratch False; hangsynth199 audit ABSENT logs 2 scratch False; health271 audit PRESENT 24923 logs 18 scratch True; assets282 audit ABSENT logs 1 scratch True; stocksess55 audit PRESENT 17762 logs 6 scratch False; push311 audit PRESENT 4669 logs 8 scratch False; tmpimage297 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE296

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE296:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets282` (2778 nonzero), `phase-pitgate51` (0 zero), `phase-push312` (1031 nonzero), `phase-status213` (7671 nonzero). Gone vs TMPIMAGE296 census scan: `phase-assets281` (2930 nonzero), `phase-hangsynth199` (0 zero), `phase-push311` (1780 nonzero), `phase-release257` (0 zero), `phase-status212` (0 zero). Changed among survivors: `phase-health271` 2037 -> 26960 (+24923, files 1 -> 2); guard/ipa/muperfect exact, status213/assets282 are new, other survivors zero unchanged.
Phase dirs excl. own 32 -> 31 (-1; +4 new -5 gone = -1; scan snapshot 31, census end 31).
Depth≤2 nonzero total 7621887 -> 7653580 (+31693; new nonzero dirs 11480, gone nonzero 4710, survivor gain 24923, net nonzero 8 (7 -> 8), net zero 23 (25 -> 23), guard/ipa/muperfect delta 0).
DU nonzero total 1366768911 -> 1366800604 (+31693). All-phase du
total 1367091742 -> 1367123435 (+31693). Zero count 25 -> 23
(depth≤2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS282 audit ABSENT at probe (logs 1, scratch True at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE296 audit PRESENT (see prior census). status213 audit ABSENT logs 1 scratch True; release258 audit PRESENT 30155 logs 3 scratch False; hangsynth199 audit ABSENT logs 2 scratch False; health271 audit PRESENT 24923 logs 18 scratch True; assets282 audit ABSENT logs 1 scratch True; stocksess55 audit PRESENT 17762 logs 6 scratch False; push311 audit PRESENT 4669 logs 8 scratch False; tmpimage297 audit ABSENT logs 1 scratch True.
Endprobe churn +0 (31 -> 31).
Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth199, tmp/phase-push311, tmp/phase-release258, tmp/phase-stocksess55 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets282, tmp/phase-health271, tmp/phase-status213.
Briefed set change vs TMPIMAGE296: status213 replaces status212, release258 replaces release257, assets282 replaces assets281, stocksess55 replaces stockready56, push311 carried (superseded briefed set this lane; hangsynth199/health271 carried).
Guard trio fd10/drivers2/pack10 remaining then 7.609/9.113/7.613 at TMPIMAGE296 probe -> now 7.578/9.083/7.582 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:51:54+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.597h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.665h) |
| tmp/phase-assets282 | 2778 | 2778 | 1 | 2026-12-12T12:51:48+02:00 | 2026-12-12T12:51:48+02:00 | ACTIVE briefed nonzero (<24h, 0.002h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.966h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.213h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.902h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.083h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.578h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.872h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.871h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.871h) |
| tmp/phase-health271 | 26960 | 26960 | 2 | 2026-12-12T12:51:52+02:00 | 2026-12-12T12:51:52+02:00 | ACTIVE briefed nonzero (<24h, 0.001h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.870h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 17.152h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.865h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.866h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.864h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.582h remaining) |
| tmp/phase-pitgate51 | 0 | 0 | 0 | 2026-12-12T12:51:51+02:00 | 2026-12-12T12:51:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.001h) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.518h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.416h) |
| tmp/phase-push312 | 1031 | 1031 | 1 | 2026-12-12T12:51:47+02:00 | 2026-12-12T12:51:47+02:00 | ACTIVE-UNKNOWN (<24h, 0.002h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.816h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.816h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.816h) |
| tmp/phase-status213 | 7671 | 7671 | 1 | 2026-12-12T12:51:44+02:00 | 2026-12-12T12:51:44+02:00 | ACTIVE briefed nonzero (<24h, 0.003h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.815h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 17.028h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.416h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.516h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.826h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth199, tmp/phase-push311, tmp/phase-release258, tmp/phase-stocksess55 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets282, tmp/phase-health271, tmp/phase-status213.
Endprobe churn: scan 31 -> census end 31 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS282 sibling audit ABSENT at probe (logs 1, scratch True at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 31 excl. own).
Nonzero depth≤2 total 7653580 B; nonzero `du -sb` total
1366800604 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367123435 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.774h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (17.152h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.917h old); touch newest 2026-12-11T19:50:13+02:00 (17.028h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:51:54+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE296/TMPIMAGE295/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:51:54+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE296 tokens
(untouched vs TMPIMAGE296); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.578 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.083 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.582 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:51:54+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.578h remaining), 
2026-12-12T21:56:52+02:00 (drivers2, 9.083h remaining), 
2026-12-12T20:26:51+02:00 (pack10, 7.582h remaining).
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
status213/release258/hangsynth199/health271/assets282/stocksess55/push311/tmpimage297 unless superseded explicitly); G4 path ≠ tmp/stockxbl
and tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.
Token: reclaim-after-crossings+G1..G6

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(ipa 19:42:46, touch 19:50:13, then fd10 guard 20:26:37,
pack10 guard 20:26:51, checkfix 20:39:06, winhostspec 21:20:57, drivers2 guard 21:56:52) —
re-census then. Prior TMPIMAGE296 hours 7.609/9.113/7.613 at its probe, TMPIMAGE295 hours 7.636/9.140/7.640 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage297.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7653580,
NONZERO_TOTAL_BYTES_DU 1366800604, ALL_PHASE_DU_TOTAL 1367123435,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.578/9.083/7.582,
prior 7.609/9.113/7.613,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status213
tmp/phase-release258 tmp/phase-hangsynth199
tmp/phase-health271 tmp/phase-assets282
tmp/phase-stocksess55 tmp/phase-push311
tmp/phase-tmpimage297
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets282
tmp/phase-health271 tmp/phase-push312
tmp/phase-pitgate51 tmp/phase-status213
tmp/stockxbl/xbl.elf,
delta arithmetic 7653580-7621887=31693,
delta arithmetic 1366800604-1366768911=31693,
delta arithmetic 1367123435-1367091742=31693,
delta arithmetic 31-32=-1,
delta arithmetic 8-7=1,
delta arithmetic 23-25=-2,
delta arithmetic 2778+11997+1668659+26960+117808+5816676+1031+7671=7653580,
delta arithmetic 2778+430722241+929689528+26960+117808+6232587+1031+7671=1366800604,
delta arithmetic 1366800604+322831=1367123435,
delta arithmetic 1366644356+2778+26960+117808+1031+7671=1366800604,
6560817152, 6587600896,
-26783744,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage297-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage297/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage297-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage297-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage297-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage297-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage297.py`,
`logs/phase-tmpimage297-*.log`.
