# TMPIMAGE309 audit — `tmp/phase-*` census #309 (REPORT ONLY)
Lane TMPIMAGE309. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage309/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage309-*.log`.
Harness: `scripts/test-tmpimage309.py`.
Sources read: `TMPIMAGE308-AUDIT.md` (29 dirs excl. own scan, 6 nonzero
7621455 B depth≤2 / 1366768479 B du, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.230h /
drivers2 8.734h / pack10 7.234h remaining then at
2026-12-12T13:12:48+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B),
`ASSETS293-AUDIT.md` sibling snapshot-or-absent: ABSENT at probe below (logs 4, scratch True).
Primary evidence: `logs/phase-tmpimage309-census.log` (probe
  2026-12-12T13:21:47+02:00, cutoff 2026-12-11T13:21:47+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status219 audit PRESENT 60487 logs 6 scratch True;
release271 audit ABSENT logs 0 scratch False;
hangsynth206 audit ABSENT logs 1 scratch False;
health281 audit ABSENT logs 18 scratch True;
assets293 audit ABSENT logs 4 scratch True;
devsess56 audit PRESENT 20648 logs 1 scratch True;
push318 audit PRESENT 4390 logs 8 scratch False;
tmpimage309 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status219 phase-release271 phase-hangsynth206 phase-health281 phase-assets293 phase-devsess56 phase-push318 phase-tmpimage309.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed slots excl. own (phase-status219, phase-health281, phase-assets293, phase-devsess56 present; phase-release271, phase-hangsynth206, phase-push318 no dir at snapshot).
Own `phase-tmpimage309` excluded from counts.
Churn TMPIMAGE308 probe (2026-12-12T13:12:48+02:00) -> this probe scan (2026-12-12T13:21:47+02:00):
`phase-assets293` 3064, `phase-devsess56` 5274, `phase-health281` 0 new at census snapshot scan vs TMPIMAGE308 census scan;
`phase-health280` 41, `phase-push317` 0 gone vs TMPIMAGE308 census scan;
survivor `phase-status219` 6274 -> 0 at snapshot scan;
no other survivor size changes (guard trio + ipa + muperfect unchanged);
ASSETS293 audit ABSENT at probe (logs 4, scratch True); sibling snapshot recorded.
End churn in census log: none (30 -> 30 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 30 -> 30 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6559227904 at probe
 (census log). TMPIMAGE308 probe token 6312239104.
DF_FREE_END 6545244160 at census end.
Arithmetic: 7623478-7621455=2023
Arithmetic: 1366770502-1366768479=2023
Arithmetic: 1367093333-1367091310=2023
Arithmetic: 30-29=1
Arithmetic: 6-6=0
Arithmetic: 24-23=1
Arithmetic: 3064+5274=8338
Arithmetic: 3064+5274-41-6274=2023
Arithmetic: 8338-41-6274=2023
Arithmetic: 1668659+11997+5816676+117808+3064+5274=7623478
Arithmetic: 929689528+430722241+6232587+117808+3064+5274=1366770502
Arithmetic: 1366770502+322831=1367093333
Arithmetic: 7621455+2023=7623478
Arithmetic: 1366768479+2023=1366770502
Arithmetic: 1367091310+2023=1367093333
Arithmetic: 24+6=30
Arithmetic: 117808+3064+5274=126146
Arithmetic: 7623478-7497332=126146
Arithmetic: 1366770502-1366644356=126146
Arithmetic: 1366644356+126146=1366770502
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6559227904-6312239104=246988800
Arithmetic: 6545244160-6559227904=-13983744
Arithmetic: 6545244160-6311362560=233881600
Arithmetic: 6559227904-6311362560=247865344
Arithmetic: 7.230-7.081=0.149
Arithmetic: 8.734-8.585=0.149
Arithmetic: 7.234-7.084=0.150
Live free vs TMPIMAGE308 probe by 246988800 B; DF volatile (-13983744 B live->end in census seconds, sibling activity, no
per-lane attribution), re-measure live before any build. Notable:
6559227904 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7623478
- NONZERO_TOTAL_BYTES_DU 1366770502
- ALL_PHASE_DU_TOTAL 1367093333
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6559227904
- DF_FREE_END 6545244160

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-308 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2, `phase-status219` briefed-active zero, `phase-health281` briefed-active zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage309` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status219/release271/hangsynth206/health281/assets293/devsess56/push318 + own — tmp/phase-status219 tmp/phase-release271 tmp/phase-hangsynth206 tmp/phase-health281 tmp/phase-assets293 tmp/phase-devsess56 tmp/phase-push318 tmp/phase-tmpimage309 — 4 of 7 briefed present at snapshot scan: phase-status219, phase-health281, phase-assets293, phase-devsess56);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, present live but not in briefed set).

Derived ACTIVE live at probe: status219 audit PRESENT 60487 logs 6 scratch True; release271 audit ABSENT logs 0 scratch False; hangsynth206 audit ABSENT logs 1 scratch False; health281 audit ABSENT logs 18 scratch True; assets293 audit ABSENT logs 4 scratch True; devsess56 audit PRESENT 20648 logs 1 scratch True; push318 audit PRESENT 4390 logs 8 scratch False; tmpimage309 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE308

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE308:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 2026-12-11T23:00:03+02:00. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets293` (3064 nonzero), `phase-devsess56` (5274 nonzero), `phase-health281` (0 zero). Gone vs TMPIMAGE308 census scan: `phase-health280` (41 nonzero), `phase-push317` (0 zero). Survivor change: `phase-status219` 6274 -> 0. No other survivor changes.
Phase dirs excl. own 29 -> 30 (+1; +3 new -2 gone = +1; scan snapshot 30, census end 30).
Depth≤2 nonzero total 7621455 -> 7623478 (+2023; new nonzero dirs 8338, survivor `phase-status219` -6274, gone nonzero 41, net nonzero 6 (6 -> 6), net zero 24 (23 -> 24), guard/ipa/muperfect delta 0).
DU nonzero total 1366768479 -> 1366770502 (+2023). All-phase du
total 1367091310 -> 1367093333 (+2023). Zero count 23 -> 24
(depth≤2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS293 audit ABSENT at probe (logs 4, scratch True at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE308 audit PRESENT (see prior census). status219 audit PRESENT 60487 logs 6 scratch True; release271 audit ABSENT logs 0 scratch False; hangsynth206 audit ABSENT logs 1 scratch False; health281 audit ABSENT logs 18 scratch True; assets293 audit ABSENT logs 4 scratch True; devsess56 audit PRESENT 20648 logs 1 scratch True; push318 audit PRESENT 4390 logs 8 scratch False; tmpimage309 audit ABSENT logs 1 scratch True.
Endprobe churn +1 (29 -> 30).
Briefed-ACTIVE absent dirs at scan: tmp/phase-release271, tmp/phase-hangsynth206, tmp/phase-push318 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status219, tmp/phase-health281, tmp/phase-assets293, tmp/phase-devsess56.
Briefed set change vs TMPIMAGE308: status219 retained, release271 replaces release269, hangsynth206 replaces hangsynth205, health281 replaces health280, assets293 replaces assets291, devsess56 retained, push318 replaces push317, tmpimage309 replaces tmpimage308.
Guard trio fd10/drivers2/pack10 remaining then 7.230/8.734/7.234 at TMPIMAGE308 probe -> now 7.081/8.585/7.084 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T13:21:47+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.094h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.163h) |
| tmp/phase-assets293 | 3064 | 3064 | 1 | 2026-12-12T13:21:35+02:00 | 2026-12-12T13:21:35+02:00 | ACTIVE (briefed nonzero <24h, 0.003h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.464h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.711h) |
| tmp/phase-devsess56 | 5274 | 5274 | 1 | 2026-12-12T13:21:37+02:00 | 2026-12-12T13:21:37+02:00 | ACTIVE (briefed nonzero <24h, 0.003h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.400h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 8.585h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.081h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.370h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.369h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.368h) |
| tmp/phase-health281 | 0 | 0 | 0 | 2026-12-12T13:21:21+02:00 | 2026-12-12T13:21:21+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.007h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.368h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 17.650h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.363h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.364h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 14.362h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.084h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.015h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.913h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.314h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.314h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.314h) |
| tmp/phase-status219 | 0 | 0 | 0 | 2026-12-12T13:21:41+02:00 | 2026-12-12T13:21:41+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.001h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.313h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 17.526h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.913h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.014h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.323h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release271, tmp/phase-hangsynth206, tmp/phase-push318 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status219, tmp/phase-health281, tmp/phase-assets293, tmp/phase-devsess56.
Endprobe churn: scan 30 -> census end 30 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS293 sibling audit ABSENT at probe (logs 4, scratch True at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
4 of 7 briefed slots excl. own at snapshot scan; census end 30 excl. own).
Nonzero depth≤2 total 7623478 B; nonzero `du -sb` total
1366770502 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367093333 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (18.273h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (17.650h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(15.415h old); touch newest 2026-12-11T19:50:13+02:00 (17.526h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T13:21:47+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE308/TMPIMAGE307/TMPRECLAIM1, re-timed live
at probe 2026-12-12T13:21:47+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE308 tokens
(untouched vs TMPIMAGE308); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.081 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 8.585 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.084 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T13:21:47+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.081h remaining),
2026-12-12T21:56:52+02:00 (drivers2, 8.585h remaining),
2026-12-12T20:26:51+02:00 (pack10, 7.084h remaining).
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
status219/release271/hangsynth206/health281/assets293/devsess56/push318/tmpimage309 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE308 hours 7.230/8.734/7.234 at its probe, TMPIMAGE307 hours 7.277/8.781/7.281 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage309.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7623478,
NONZERO_TOTAL_BYTES_DU 1366770502, ALL_PHASE_DU_TOTAL 1367093333,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.081/8.585/7.084,
prior 7.230/8.734/7.234,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status219
tmp/phase-release271 tmp/phase-hangsynth206
tmp/phase-health281 tmp/phase-assets293
tmp/phase-devsess56 tmp/phase-push318
tmp/phase-tmpimage309
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7623478-7621455=2023,
delta arithmetic 1366770502-1366768479=2023,
delta arithmetic 1367093333-1367091310=2023,
delta arithmetic 30-29=1,
delta arithmetic 24+6=30,
6559227904, 6312239104,
246988800,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage309-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage309/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage309-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage309-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage309-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage309-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage309.py`,
`logs/phase-tmpimage309-*.log`.
