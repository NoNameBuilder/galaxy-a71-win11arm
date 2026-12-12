# TMPIMAGE310 audit — `tmp/phase-*` census #310 (REPORT ONLY)
Lane TMPIMAGE310. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage310/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage310-*.log`.
Harness: `scripts/test-tmpimage310.py`.
Sources read: `TMPIMAGE309-AUDIT.md` (30 dirs excl. own scan, 6 nonzero
7623478 B depth≤2 / 1366770502 B du, 24 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.081h /
drivers2 8.585h / pack10 7.084h remaining then at
2026-12-12T13:21:47+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B),
`ASSETS294-AUDIT.md` sibling snapshot-or-absent: ABSENT at probe below (logs 0, scratch False).
Primary evidence: `logs/phase-tmpimage310-census.log` (probe
  2026-12-12T13:26:10+02:00, cutoff 2026-12-11T13:26:10+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status219 audit PRESENT 58096 logs 6 scratch True;
release272 audit PRESENT 30619 logs 5 scratch False;
hangsynth206 audit ABSENT logs 6 scratch False;
shafix106 audit PRESENT 4181 logs 6 scratch False;
assets294 audit ABSENT logs 0 scratch False;
phoneready56 audit PRESENT 10945 logs 2 scratch True;
push319 audit PRESENT 4566 logs 6 scratch True;
tmpimage310 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status219 phase-release272 phase-hangsynth206 phase-shafix106 phase-assets294 phase-phoneready56 phase-push319 phase-tmpimage310.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-status219, phase-phoneready56, phase-push319 present; phase-release272, phase-hangsynth206, phase-shafix106, phase-assets294 no dir at snapshot).
Own `phase-tmpimage310` excluded from counts.
Churn TMPIMAGE309 probe (2026-12-12T13:21:47+02:00) -> this probe scan (2026-12-12T13:26:10+02:00):
`phase-hangsynth207` 0, `phase-phoneready56` 0, `phase-push319` 0 new at census snapshot scan vs TMPIMAGE309 census scan;
`phase-assets293` 3064, `phase-devsess56` 5274, `phase-health281` 0 gone vs TMPIMAGE309 census scan;
survivor `phase-status219` 0 -> 2565 at snapshot scan;
no other survivor size changes (guard trio + ipa + muperfect unchanged);
ASSETS294 audit ABSENT at probe (logs 0, scratch False); sibling snapshot recorded.
End churn in census log: none (30 -> 30 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 30 -> 30 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6485032960 at probe
 (census log). TMPIMAGE309 probe token 6559227904.
DF_FREE_END 6484570112 at census end.
Arithmetic: 7617705-7623478=-5773
Arithmetic: 1366764729-1366770502=-5773
Arithmetic: 1367087560-1367093333=-5773
Arithmetic: 30-30=0
Arithmetic: 5-6=-1
Arithmetic: 25-24=1
Arithmetic: 3064+5274=8338
Arithmetic: 2565-3064-5274=-5773
Arithmetic: 8338-2565=5773
Arithmetic: 1668659+11997+5816676+117808+2565=7617705
Arithmetic: 929689528+430722241+6232587+117808+2565=1366764729
Arithmetic: 1366764729+322831=1367087560
Arithmetic: 7623478-5773=7617705
Arithmetic: 1366770502-5773=1366764729
Arithmetic: 1367093333-5773=1367087560
Arithmetic: 25+5=30
Arithmetic: 117808+2565=120373
Arithmetic: 7617705-7497332=120373
Arithmetic: 1366764729-1366644356=120373
Arithmetic: 1366644356+120373=1366764729
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6485032960-6559227904=-74194944
Arithmetic: 6484570112-6485032960=-462848
Arithmetic: 6484570112-6545244160=-60674048
Arithmetic: 6485032960-6545244160=-60211200
Arithmetic: 7.081-7.007=0.074
Arithmetic: 8.585-8.512=0.073
Arithmetic: 7.084-7.011=0.073
Arithmetic: 2565-0=2565
Live free vs TMPIMAGE309 probe by -74194944 B; DF volatile (-462848 B live->end in census seconds, sibling activity, no
per-lane attribution), re-measure live before any build. Notable:
6485032960 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7617705
- NONZERO_TOTAL_BYTES_DU 1366764729
- ALL_PHASE_DU_TOTAL 1367087560
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6485032960
- DF_FREE_END 6484570112

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-309 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2, `phase-phoneready56` briefed-active zero, `phase-push319` briefed-active zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage310` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status219/release272/hangsynth206/shafix106/assets294/phoneready56/push319 + own — tmp/phase-status219 tmp/phase-release272 tmp/phase-hangsynth206 tmp/phase-shafix106 tmp/phase-assets294 tmp/phase-phoneready56 tmp/phase-push319 tmp/phase-tmpimage310 — 3 of 7 briefed present at snapshot scan: phase-status219, phase-phoneready56, phase-push319);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-hangsynth207, present live but not in briefed set).

Derived ACTIVE live at probe: status219 audit PRESENT 58096 logs 6 scratch True; release272 audit PRESENT 30619 logs 5 scratch False; hangsynth206 audit ABSENT logs 6 scratch False; shafix106 audit PRESENT 4181 logs 6 scratch False; assets294 audit ABSENT logs 0 scratch False; phoneready56 audit PRESENT 10945 logs 2 scratch True; push319 audit PRESENT 4566 logs 6 scratch True; tmpimage310 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE309

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE309:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 2026-12-11T23:00:03+02:00. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-hangsynth207` (0 zero), `phase-phoneready56` (0 zero), `phase-push319` (0 zero). Gone vs TMPIMAGE309 census scan: `phase-assets293` (3064 nonzero), `phase-devsess56` (5274 nonzero), `phase-health281` (0 zero). Survivor change: `phase-status219` 0 -> 2565. No other survivor changes.
Phase dirs excl. own 30 -> 30 (0; +3 new -3 gone = 0; scan snapshot 30, census end 30).
Depth≤2 nonzero total 7623478 -> 7617705 (-5773; new nonzero dirs 0, survivor `phase-status219` +2565, gone nonzero 8338, net nonzero 5 (6 -> 5), net zero 25 (24 -> 25), guard/ipa/muperfect delta 0).
DU nonzero total 1366770502 -> 1366764729 (-5773). All-phase du
total 1367093333 -> 1367087560 (-5773). Zero count 24 -> 25
(depth≤2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS294 audit ABSENT at probe (logs 0, scratch False at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE309 audit PRESENT (see prior census). status219 audit PRESENT 58096 logs 6 scratch True; release272 audit PRESENT 30619 logs 5 scratch False; hangsynth206 audit ABSENT logs 6 scratch False; shafix106 audit PRESENT 4181 logs 6 scratch False; assets294 audit ABSENT logs 0 scratch False; phoneready56 audit PRESENT 10945 logs 2 scratch True; push319 audit PRESENT 4566 logs 6 scratch True; tmpimage310 audit ABSENT logs 1 scratch True.
Endprobe churn 0 (30 -> 30).
Briefed-ACTIVE absent dirs at scan: tmp/phase-release272, tmp/phase-hangsynth206, tmp/phase-shafix106, tmp/phase-assets294 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status219, tmp/phase-phoneready56, tmp/phase-push319.
Briefed set change vs TMPIMAGE309: status219 retained, release272 replaces release271, hangsynth206 retained, shafix106 replaces health281, assets294 replaces assets293, phoneready56 replaces devsess56, push319 replaces push318, tmpimage310 replaces tmpimage309.
Guard trio fd10/drivers2/pack10 remaining then 7.081/8.585/7.084 at TMPIMAGE309 probe -> now 7.007/8.512/7.011 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T13:26:10+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.167h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.236h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.537h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.784h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.473h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 8.512h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.007h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.443h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.442h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.441h) |
| tmp/phase-hangsynth207 | 0 | 0 | 0 | 2026-12-12T13:25:41+02:00 | 2026-12-12T13:25:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.008h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.441h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 17.723h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.436h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.437h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 14.435h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.011h remaining) |
| tmp/phase-phoneready56 | 0 | 0 | 0 | 2026-12-12T13:25:03+02:00 | 2026-12-12T13:25:03+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.019h) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.089h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.986h) |
| tmp/phase-push319 | 0 | 0 | 0 | 2026-12-12T13:22:10+02:00 | 2026-12-12T13:22:10+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.067h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.387h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.387h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.387h) |
| tmp/phase-status219 | 2565 | 2565 | 1 | 2026-12-12T13:24:01+02:00 | 2026-12-12T13:24:01+02:00 | ACTIVE (briefed nonzero <24h, 0.036h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.386h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 17.599h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.987h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.087h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.396h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release272, tmp/phase-hangsynth206, tmp/phase-shafix106, tmp/phase-assets294 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status219, tmp/phase-phoneready56, tmp/phase-push319.
Endprobe churn: scan 30 -> census end 30 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS294 sibling audit ABSENT at probe (logs 0, scratch False at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 30 excl. own).
Nonzero depth≤2 total 7617705 B; nonzero `du -sb` total
1366764729 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367087560 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (18.346h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (17.723h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(15.488h old); touch newest 2026-12-11T19:50:13+02:00 (17.599h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T13:26:10+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE309/TMPIMAGE308/TMPRECLAIM1, re-timed live
at probe 2026-12-12T13:26:10+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE309 tokens
(untouched vs TMPIMAGE309); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.007 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 8.512 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.011 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T13:26:10+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.007h remaining),
2026-12-12T21:56:52+02:00 (drivers2, 8.512h remaining),
2026-12-12T20:26:51+02:00 (pack10, 7.011h remaining).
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
status219/release272/hangsynth206/shafix106/assets294/phoneready56/push319/tmpimage310 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE309 hours 7.081/8.585/7.084 at its probe, TMPIMAGE308 hours 7.230/8.734/7.234 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage310.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7617705,
NONZERO_TOTAL_BYTES_DU 1366764729, ALL_PHASE_DU_TOTAL 1367087560,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.007/8.512/7.011,
prior 7.081/8.585/7.084,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status219
tmp/phase-release272 tmp/phase-hangsynth206
tmp/phase-shafix106 tmp/phase-assets294
tmp/phase-phoneready56 tmp/phase-push319
tmp/phase-tmpimage310
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-hangsynth207
tmp/stockxbl/xbl.elf,
delta arithmetic 7617705-7623478=-5773,
delta arithmetic 1366764729-1366770502=-5773,
delta arithmetic 1367087560-1367093333=-5773,
delta arithmetic 30-30=0,
delta arithmetic 25+5=30,
6485032960, 6559227904,
-74194944,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage310-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage310/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage310-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage310-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage310-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage310-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage310.py`,
`logs/phase-tmpimage310-*.log`.
