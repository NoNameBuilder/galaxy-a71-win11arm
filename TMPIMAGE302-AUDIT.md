# TMPIMAGE302 audit — `tmp/phase-*` census #302 (REPORT ONLY)
Lane TMPIMAGE302. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage302/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage302-*.log`.
Harness: `scripts/test-tmpimage302.py`.
Sources read: `TMPIMAGE301-AUDIT.md` (28 dirs excl. own scan, 4 nonzero
7615140 B depth≤2 / 1366762164 B du at that census; 24 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.442h /
drivers2 8.946h / pack10 7.445h remaining then at
2026-12-12T13:00:07+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6444163072 at TMPIMAGE301),
`ASSETS286-AUDIT.md` sibling snapshot-or-absent: PRESENT 27026 at probe below (logs 4, scratch True); PRESENT at TMPIMAGE301 probe as ASSETS285 sibling rule carried, ASSETS286 itself present this lane.
Primary evidence: `logs/phase-tmpimage302-census.log` (probe
  2026-12-12T13:01:42+02:00, cutoff 2026-12-11T13:01:42+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status215 audit PRESENT 58089 logs 6 scratch False;
release263 audit PRESENT 30258 logs 1 scratch True;
hangsynth202 audit ABSENT logs 1 scratch True;
health274 audit PRESENT 25727 logs 19 scratch True;
assets286 audit PRESENT 27026 logs 4 scratch True;
stocksess56 audit PRESENT 18038 logs 0 scratch True;
push314 audit ABSENT logs 1 scratch True;
tmpimage302 audit ABSENT logs 1 scratch True;
ACTIVE_NAMES phase-status215 phase-release263 phase-hangsynth202 phase-health274 phase-assets286 phase-stocksess56 phase-push314 phase-tmpimage302.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
6 of 7 briefed slots excl. own (phase-assets286, phase-hangsynth202, phase-health274, phase-push314, phase-release263, phase-stocksess56 present; phase-status215 no dir at snapshot).
Own `phase-tmpimage302` excluded from counts.
Churn TMPIMAGE301 probe (2026-12-12T13:00:07+02:00) -> this probe scan (2026-12-12T13:01:42+02:00):
`phase-status215` dir gone vs TMPIMAGE301 census scan;
`phase-assets286`, `phase-hangsynth202`, `phase-push314`, `phase-release263`, `phase-stocksess56` dirs new at census snapshot scan vs TMPIMAGE301 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS286 audit PRESENT 27026 at probe (logs 4, scratch True); sibling snapshot recorded.
End churn in census log: health274 audit 25727 -> 25869, stocksess56 audit 18038 -> 18323, assets286 logs 4 -> 6 during census minutes — snapshot only, probe tokens above govern.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 32 -> 32 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6431821824 at probe
 (census log). TMPIMAGE301 probe token 6444163072.
DF_FREE_END 6431236096 at census end.
Arithmetic: 7666560-7615140=51420
Arithmetic: 1366813584-1366762164=51420
Arithmetic: 1367136415-1367084995=51420
Arithmetic: 32-28=4
Arithmetic: 7-4=3
Arithmetic: 25-24=1
Arithmetic: 27453+6205+17762=51420
Arithmetic: 27453+11997+1668659+117808+5816676+6205+17762=7666560
Arithmetic: 27453+430722241+929689528+117808+6232587+6205+17762=1366813584
Arithmetic: 1366813584+322831=1367136415
Arithmetic: 1366762164+51420=1366813584
Arithmetic: 7615140+51420=7666560
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6431821824-6444163072=-12341248
Arithmetic: 6431236096-6431821824=-585728
Arithmetic: 6431236096-6448283648=-17047552
Arithmetic: 7.442-7.415=0.027
Arithmetic: 8.946-8.919=0.027
Arithmetic: 7.445-7.419=0.026
Arithmetic: 7615140+51420=7666560
Live free vs TMPIMAGE301 probe by -12341248 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6431821824 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 32
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7666560
- NONZERO_TOTAL_BYTES_DU 1366813584
- ALL_PHASE_DU_TOTAL 1367136415
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6431821824
- DF_FREE_END 6431236096

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-301 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage302` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status215/release263/hangsynth202/health274/assets286/stocksess56/push314 + own — tmp/phase-status215 tmp/phase-release263 tmp/phase-hangsynth202 tmp/phase-health274 tmp/phase-assets286 tmp/phase-stocksess56 tmp/phase-push314 tmp/phase-tmpimage302 — 6 of 7 briefed present at snapshot scan: assets286, hangsynth202, health274, push314, release263, stocksess56);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa).

Derived ACTIVE live at probe: status215 audit PRESENT 58089 logs 6 scratch False; release263 audit PRESENT 30258 logs 1 scratch True; hangsynth202 audit ABSENT logs 1 scratch True; health274 audit PRESENT 25727 logs 19 scratch True; assets286 audit PRESENT 27026 logs 4 scratch True; stocksess56 audit PRESENT 18038 logs 0 scratch True; push314 audit ABSENT logs 1 scratch True; tmpimage302 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE301

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE301:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 2026-12-11T23:00:03+02:00. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets286` (27453 nonzero), `phase-hangsynth202` (0 zero), `phase-push314` (6205 nonzero), `phase-release263` (0 zero), `phase-stocksess56` (17762 nonzero). Gone vs TMPIMAGE301 census scan: `phase-status215` (0 zero). Changed among survivors: none nonzero (assets286/push314/stocksess56 nonzero new; hangsynth202/release263 zero new); guard/ipa/muperfect exact, other survivors zero unchanged.
Phase dirs excl. own 28 -> 32 (+4; +5 new -1 gone = +4; scan snapshot 32, census end 32).
Depth≤2 nonzero total 7615140 -> 7666560 (+51420; new nonzero dirs 51420, gone nonzero 0, survivor gain 0, net nonzero 7 (4 -> 7), net zero 25 (24 -> 25), guard/ipa/muperfect delta 0).
DU nonzero total 1366762164 -> 1366813584 (+51420). All-phase du
total 1367084995 -> 1367136415 (+51420). Zero count 24 -> 25
(depth≤2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS286 audit PRESENT 27026 at probe (logs 4, scratch True at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE301 audit PRESENT (see prior census). status215 audit PRESENT 58089 logs 6 scratch False; release263 audit PRESENT 30258 logs 1 scratch True; hangsynth202 audit ABSENT logs 1 scratch True; health274 audit PRESENT 25727 logs 19 scratch True; assets286 audit PRESENT 27026 logs 4 scratch True; stocksess56 audit PRESENT 18038 logs 0 scratch True; push314 audit ABSENT logs 1 scratch True; tmpimage302 audit ABSENT logs 1 scratch True.
Endprobe churn +0 (32 -> 32).
Briefed-ACTIVE absent dirs at scan: tmp/phase-status215 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets286, tmp/phase-hangsynth202, tmp/phase-health274, tmp/phase-push314, tmp/phase-release263, tmp/phase-stocksess56.
Briefed set change vs TMPIMAGE301: release263 replaces release262, hangsynth202 replaces hangsynth201, assets286 replaces assets285, stocksess56 replaces stockready57, push314 replaces push313, tmpimage302 replaces tmpimage301 (superseded briefed set this lane; status215/health274 carried).
Guard trio fd10/drivers2/pack10 remaining then 7.442/8.946/7.445 at TMPIMAGE301 probe -> now 7.415/8.919/7.419 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T13:01:42+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.760h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.828h) |
| tmp/phase-assets286 | 27453 | 27453 | 3 | 2026-12-12T13:00:59+02:00 | 2026-12-12T13:01:06+02:00 | ACTIVE briefed nonzero (<24h, 0.010h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.129h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.377h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.065h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 8.919h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.415h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.035h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.035h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.034h) |
| tmp/phase-hangsynth202 | 0 | 0 | 0 | 2026-12-12T13:01:11+02:00 | 2026-12-12T13:01:11+02:00 | ZERO (ACTIVE briefed <24h, 0.009h) |
| tmp/phase-health274 | 0 | 0 | 0 | 2026-12-12T12:59:15+02:00 | 2026-12-12T12:59:15+02:00 | ZERO (ACTIVE briefed <24h, 0.041h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.034h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 17.315h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.028h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.029h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 14.027h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.419h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.681h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.579h) |
| tmp/phase-push314 | 6205 | 6205 | 4 | 2026-12-12T13:00:52+02:00 | 2026-12-12T13:00:52+02:00 | ACTIVE briefed nonzero (<24h, 0.014h) |
| tmp/phase-release263 | 0 | 0 | 0 | 2026-12-12T13:00:52+02:00 | 2026-12-12T13:00:52+02:00 | ZERO (ACTIVE briefed <24h, 0.014h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.980h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.979h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.979h) |
| tmp/phase-stocksess56 | 17762 | 17762 | 1 | 2026-12-12T13:01:08+02:00 | 2026-12-12T13:01:08+02:00 | ACTIVE briefed nonzero (<24h, 0.009h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.979h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 17.191h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.579h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.679h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.989h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status215 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets286, tmp/phase-hangsynth202, tmp/phase-health274, tmp/phase-push314, tmp/phase-release263, tmp/phase-stocksess56.
Endprobe churn: scan 32 -> census end 32 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS286 sibling audit PRESENT 27026 at probe (logs 4, scratch True at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 32 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
6 of 7 briefed slots excl. own at snapshot scan; census end 32 excl. own).
Nonzero depth≤2 total 7666560 B; nonzero `du -sb` total
1366813584 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367136415 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.938h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (17.315h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(15.081h old); touch newest 2026-12-11T19:50:13+02:00 (17.191h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T13:01:42+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE301/TMPIMAGE300/TMPRECLAIM1, re-timed live
at probe 2026-12-12T13:01:42+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE301 tokens
(untouched vs TMPIMAGE301); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.415 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 8.919 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.419 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T13:01:42+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.415h remaining),
2026-12-12T21:56:52+02:00 (drivers2, 8.919h remaining),
2026-12-12T20:26:51+02:00 (pack10, 7.419h remaining).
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
status215/release263/hangsynth202/health274/assets286/stocksess56/push314/tmpimage302 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE301 hours 7.442/8.946/7.445 at its probe, TMPIMAGE300 hours 7.490/8.995/7.494 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage302.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 32, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7666560,
NONZERO_TOTAL_BYTES_DU 1366813584, ALL_PHASE_DU_TOTAL 1367136415,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.415/8.919/7.419,
prior 7.442/8.946/7.445,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status215
tmp/phase-release263 tmp/phase-hangsynth202
tmp/phase-health274 tmp/phase-assets286
tmp/phase-stocksess56 tmp/phase-push314
tmp/phase-tmpimage302
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health274
tmp/phase-status215
tmp/stockxbl/xbl.elf,
delta arithmetic 7666560-7615140=51420,
delta arithmetic 1366813584-1366762164=51420,
delta arithmetic 1367136415-1367084995=51420,
delta arithmetic 32-28=4,
delta arithmetic 7-4=3,
delta arithmetic 25-24=1,
delta arithmetic 27453+6205+17762=51420,
delta arithmetic 27453+11997+1668659+117808+5816676+6205+17762=7666560,
delta arithmetic 27453+430722241+929689528+117808+6232587+6205+17762=1366813584,
delta arithmetic 1366813584+322831=1367136415,
delta arithmetic 1366762164+51420=1366813584,
6431821824, 6444163072,
-12341248,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage302-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage302/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage302-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage302-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage302-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage302-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage302.py`,
`logs/phase-tmpimage302-*.log`.
