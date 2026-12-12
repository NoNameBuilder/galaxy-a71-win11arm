# TMPIMAGE306 audit — `tmp/phase-*` census #306 (REPORT ONLY)
Lane TMPIMAGE306. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage306/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage306-*.log`.
Harness: `scripts/test-tmpimage306.py`.
Sources read: `TMPIMAGE305-AUDIT.md` (29 dirs excl. own scan, 7 nonzero
7621691 B depth≤2 / 1366768715 B du, 22 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.323h /
drivers2 8.827h / pack10 7.327h remaining then at
2026-12-12T13:07:15+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B),
`ASSETS290-AUDIT.md` sibling snapshot-or-absent: ABSENT at probe below (logs 1, scratch True).
Primary evidence: `logs/phase-tmpimage306-census.log` (probe
  2026-12-12T13:08:42+02:00, cutoff 2026-12-11T13:08:42+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status218 audit ABSENT logs 2 scratch False;
release267 audit PRESENT 30203 logs 5 scratch False;
hangsynth204 audit ABSENT logs 2 scratch False;
health278 audit PRESENT 23725 logs 17 scratch True;
assets290 audit ABSENT logs 1 scratch True;
stockready58 audit PRESENT 8845 logs 6 scratch False;
push316 audit ABSENT logs 3 scratch True;
tmpimage306 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status218 phase-release267 phase-hangsynth204 phase-health278 phase-assets290 phase-stockready58 phase-push316 phase-tmpimage306.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-assets290, phase-health278, phase-push316 present; phase-status218, phase-release267, phase-hangsynth204, phase-stockready58 no dir at snapshot).
Own `phase-tmpimage306` excluded from counts.
Churn TMPIMAGE305 probe (2026-12-12T13:07:15+02:00) -> this probe scan (2026-12-12T13:08:42+02:00):
`phase-assets289`, `phase-shafix103` dirs gone vs TMPIMAGE305 census scan;
`phase-health278`, `phase-release268`, `phase-stocksess57` dirs new zero + `phase-assets290` new nonzero at census snapshot scan vs TMPIMAGE305 census scan;
`phase-push316` changed 3301 -> 4829 (+1528);
guard trio + ipa + muperfect unchanged;
ASSETS290 audit ABSENT at probe (logs 1, scratch True); sibling snapshot recorded.
End churn in census log: none (31 -> 31 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 31 -> 31 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6390804480 at probe
 (census log). TMPIMAGE305 probe token 6415126528.
DF_FREE_END 6378074112 at census end.
Arithmetic: 7623183-7621691=1492
Arithmetic: 1366770207-1366768715=1492
Arithmetic: 1367093038-1367091546=1492
Arithmetic: 31-29=2
Arithmetic: 6-7=-1
Arithmetic: 25-22=3
Arithmetic: 3214+1528=4742
Arithmetic: 2914+336=3250
Arithmetic: 4742-3250=1492
Arithmetic: 3214+4829=8043
Arithmetic: 4829-3301=1528
Arithmetic: 3214+11997+1668659+117808+5816676+4829=7623183
Arithmetic: 3214+430722241+929689528+117808+6232587+4829=1366770207
Arithmetic: 1366770207+322831=1367093038
Arithmetic: 7621691+1492=7623183
Arithmetic: 1366768715+1492=1366770207
Arithmetic: 1367091546+1492=1367093038
Arithmetic: 25+6=31
Arithmetic: 117808+3214+4829=125851
Arithmetic: 7623183-7497332=125851
Arithmetic: 1366770207-1366644356=125851
Arithmetic: 1366644356+125851=1366770207
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6390804480-6415126528=-24322048
Arithmetic: 6378074112-6390804480=-12730368
Arithmetic: 6378074112-6414774272=-36700160
Arithmetic: 6378074112-6415126528=-37052416
Arithmetic: 6390804480-6414774272=-23969792
Arithmetic: 7.323-7.299=0.024
Arithmetic: 8.827-8.803=0.024
Arithmetic: 7.327-7.303=0.024
Live free vs TMPIMAGE305 probe by -24322048 B; DF volatile (-12730368 B live->end in census seconds, sibling activity, no
per-lane attribution), re-measure live before any build. Notable:
6390804480 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7623183
- NONZERO_TOTAL_BYTES_DU 1366770207
- ALL_PHASE_DU_TOTAL 1367093038
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6390804480
- DF_FREE_END 6378074112

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-305 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage306` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status218/release267/hangsynth204/health278/assets290/stockready58/push316 + own — tmp/phase-status218 tmp/phase-release267 tmp/phase-hangsynth204 tmp/phase-health278 tmp/phase-assets290 tmp/phase-stockready58 tmp/phase-push316 tmp/phase-tmpimage306 — 3 of 7 briefed present at snapshot scan: assets290, health278, push316);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-release268, phase-stocksess57, present live but not in briefed set).

Derived ACTIVE live at probe: status218 audit ABSENT logs 2 scratch False; release267 audit PRESENT 30203 logs 5 scratch False; hangsynth204 audit ABSENT logs 2 scratch False; health278 audit PRESENT 23725 logs 17 scratch True; assets290 audit ABSENT logs 1 scratch True; stockready58 audit PRESENT 8845 logs 6 scratch False; push316 audit ABSENT logs 3 scratch True; tmpimage306 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE305

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE305:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 2026-12-11T23:00:03+02:00. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets290` (3214 nonzero), `phase-health278` (0 zero), `phase-release268` (0 zero), `phase-stocksess57` (0 zero). Gone vs TMPIMAGE305 census scan: `phase-assets289` (2914 nonzero), `phase-shafix103` (336 nonzero). Changed among survivors: `phase-push316` 3301 -> 4829 (+1528).
Phase dirs excl. own 29 -> 31 (+2; +4 new -2 gone = +2; scan snapshot 31, census end 31).
Depth≤2 nonzero total 7621691 -> 7623183 (+1492; new nonzero dirs 3214, survivor gain 1528, gone nonzero 3250, net nonzero 6 (7 -> 6), net zero 25 (22 -> 25), guard/ipa/muperfect delta 0).
DU nonzero total 1366768715 -> 1366770207 (+1492). All-phase du
total 1367091546 -> 1367093038 (+1492). Zero count 22 -> 25
(depth≤2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS290 audit ABSENT at probe (logs 1, scratch True at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE305 audit PRESENT (see prior census). status218 audit ABSENT logs 2 scratch False; release267 audit PRESENT 30203 logs 5 scratch False; hangsynth204 audit ABSENT logs 2 scratch False; health278 audit PRESENT 23725 logs 17 scratch True; assets290 audit ABSENT logs 1 scratch True; stockready58 audit PRESENT 8845 logs 6 scratch False; push316 audit ABSENT logs 3 scratch True; tmpimage306 audit ABSENT logs 1 scratch True.
Endprobe churn +2 (29 -> 31).
Briefed-ACTIVE absent dirs at scan: tmp/phase-status218, tmp/phase-release267, tmp/phase-hangsynth204, tmp/phase-stockready58 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets290, tmp/phase-health278, tmp/phase-push316.
Briefed set change vs TMPIMAGE305: status218 replaces status217, release267 replaces release266, hangsynth204 retained, health278 new slot replacing shafix103 (shafix103 was present at TMPIMAGE305, gone now), assets290 replaces assets289, stockready58 new slot replacing phoneready55, push316 retained, tmpimage306 replaces tmpimage305.
Guard trio fd10/drivers2/pack10 remaining then 7.323/8.827/7.327 at TMPIMAGE305 probe -> now 7.299/8.803/7.303 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T13:08:42+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.876h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.945h) |
| tmp/phase-assets290 | 3214 | 3214 | 1 | 2026-12-12T13:08:13+02:00 | 2026-12-12T13:08:13+02:00 | ACTIVE briefed nonzero (<24h, 0.008h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.246h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.493h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.182h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 8.803h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.299h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.152h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.151h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.150h) |
| tmp/phase-health278 | 0 | 0 | 0 | 2026-12-12T13:08:02+02:00 | 2026-12-12T13:08:02+02:00 | ZERO (ACTIVE briefed <24h, 0.011h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.150h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 17.432h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.144h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.146h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 14.144h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.303h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.797h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.695h) |
| tmp/phase-push316 | 4829 | 4829 | 3 | 2026-12-12T13:07:16+02:00 | 2026-12-12T13:07:16+02:00 | ACTIVE briefed nonzero (<24h, 0.024h) |
| tmp/phase-release268 | 0 | 0 | 0 | 2026-12-12T13:08:42+02:00 | 2026-12-12T13:08:42+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.000h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.096h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.096h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.096h) |
| tmp/phase-stocksess57 | 0 | 0 | 0 | 2026-12-12T13:08:37+02:00 | 2026-12-12T13:08:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.001h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.095h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 17.308h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.695h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.796h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.105h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status218, tmp/phase-release267, tmp/phase-hangsynth204, tmp/phase-stockready58 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets290, tmp/phase-health278, tmp/phase-push316.
Endprobe churn: scan 31 -> census end 31 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS290 sibling audit ABSENT at probe (logs 1, scratch True at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 31 excl. own).
Nonzero depth≤2 total 7623183 B; nonzero `du -sb` total
1366770207 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367093038 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (18.054h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (17.432h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(15.197h old); touch newest 2026-12-11T19:50:13+02:00 (17.308h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T13:08:42+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE305/TMPIMAGE304/TMPRECLAIM1, re-timed live
at probe 2026-12-12T13:08:42+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE305 tokens
(untouched vs TMPIMAGE305); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.299 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 8.803 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.303 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T13:08:42+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.299h remaining),
2026-12-12T21:56:52+02:00 (drivers2, 8.803h remaining),
2026-12-12T20:26:51+02:00 (pack10, 7.303h remaining).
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
status218/release267/hangsynth204/health278/assets290/stockready58/push316/tmpimage306 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE305 hours 7.323/8.827/7.327 at its probe, TMPIMAGE304 hours 7.347/8.851/7.351 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage306.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7623183,
NONZERO_TOTAL_BYTES_DU 1366770207, ALL_PHASE_DU_TOTAL 1367093038,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.299/8.803/7.303,
prior 7.323/8.827/7.327,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status218
tmp/phase-release267 tmp/phase-hangsynth204
tmp/phase-health278 tmp/phase-assets290
tmp/phase-stockready58 tmp/phase-push316
tmp/phase-tmpimage306
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7623183-7621691=1492,
delta arithmetic 1366770207-1366768715=1492,
delta arithmetic 1367093038-1367091546=1492,
delta arithmetic 31-29=2,
delta arithmetic 25+6=31,
6390804480, 6415126528,
-24322048,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage306-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage306/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage306-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage306-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage306-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage306-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage306.py`,
`logs/phase-tmpimage306-*.log`.
