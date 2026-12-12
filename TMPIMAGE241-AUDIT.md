# TMPIMAGE241 audit — `tmp/phase-*` census #241 (REPORT ONLY)
Lane TMPIMAGE241. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage241/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage241-*.log`.
Harness: `scripts/test-tmpimage241.py`.
Sources read: `TMPIMAGE240-AUDIT.md` (28 dirs excl. own scan, 6 nonzero
  7624306 B depth≤2 / 1366771330 B du, 22 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 10.491h /
  drivers2 11.995h / pack10 10.495h remaining then at
  2026-12-12T09:57:09+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS230-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 34493 at probe below, logs 10, scratch ABSENT).
Primary evidence: `logs/phase-tmpimage241-census.log` (probe
 2026-12-12T10:01:39+02:00, cutoff 2026-12-11T10:01:39+02:00;
 end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status181 audit ABSENT logs 2 scratch PRESENT;
release204 audit 30692 logs 5 scratch ABSENT;
hangsynth165 audit ABSENT logs 2 scratch ABSENT;
health221 audit 20204 logs 17 scratch PRESENT;
assets230 audit 34493 logs 10 scratch ABSENT;
devsess42 audit 20015 logs 3 scratch ABSENT;
push278 audit ABSENT logs 1 scratch PRESENT;
tmpimage241 audit ABSENT logs 1 scratch PRESENT;
tmpimage240 audit 20099 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status181 phase-release204 phase-hangsynth165 phase-health221 phase-assets230 phase-devsess42 phase-push278 phase-tmpimage241.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 3 of 7 briefed slots excl. own (phase-status181, phase-health221, phase-push278 present; phase-release204, phase-hangsynth165, phase-assets230, phase-devsess42 no dir at snapshot).
Own `phase-tmpimage241` excluded from counts.
Churn TMPIMAGE240 probe (2026-12-12T09:57:09+02:00) -> this probe scan (2026-12-12T10:01:39+02:00):
`phase-assets228` dir gone vs TMPIMAGE240 census scan;
`phase-health221`, `phase-push278` dirs new at census snapshot scan vs TMPIMAGE240 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS230 audit PRESENT 34493 at probe (logs 10, scratch ABSENT; snapshot only, may churn after probe).
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 29 -> 29 excl. own (listdir only, no sizes; no change in census log).
Disk watch: census-live DF_FREE_LIVE 7354912768 at probe
(census log). TMPIMAGE240 probe token 7370719232.
Arithmetic: 7354912768-7370719232=-15806464
Arithmetic: 7358038016-7370354688=-12316672
Arithmetic: 7358038016-7370719232=-12681216
Arithmetic: 7706397-7624306=82091
Arithmetic: 1366853421-1366771330=82091
Arithmetic: 1367176252-1367094161=82091
Arithmetic: 29-28=1
Arithmetic: 7-6=1
Arithmetic: 22-22=0
Arithmetic: 23437+1641=25078
Arithmetic: 66179-6112=60067
Arithmetic: 25078-3054+60067=82091
Arithmetic: 11997+1668659+23437+117808+5816676+1641+66179=7706397
Arithmetic: 430722241+929689528+23437+117808+6232587+1641+66179=1366853421
Arithmetic: 1366853421+322831=1367176252
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE240 probe by -15806464 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7354912768 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7706397
- NONZERO_TOTAL_BYTES_DU 1366853421
- ALL_PHASE_DU_TOTAL 1367176252
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7354912768
- DF_FREE_END 7358038016

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-240 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage241` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status181/release204/hangsynth165/health221/assets230/devsess42/push278 + own — tmp/phase-status181 tmp/phase-release204 tmp/phase-hangsynth165 tmp/phase-health221 tmp/phase-assets230 tmp/phase-devsess42 tmp/phase-push278 tmp/phase-tmpimage241 — 3 of 7 briefed present at snapshot scan: status181, health221, push278);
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

## Delta vs TMPIMAGE240

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE240:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE240 census scan: `phase-assets228`.
New at census snapshot scan: `phase-health221`, `phase-push278`.
Phase dirs excl. own 28 -> 29 (+1; +2 new (health221, push278) -1 gone (assets228) = +1; scan snapshot 29, census end 29).
Depth≤2 nonzero total 7624306 -> 7706397 (+82091; new nonzero +25078 (health221 23437 + push278 1641),
gone nonzero -3054 (assets228 3054),
status181 growth +60067 (6112 -> 66179),
gone zero +0 dirs,
new zero +0 dirs,
guard/ipa/muperfect delta 0,
net +82091).
Arithmetic: 7706397-7624306=82091
Arithmetic: 1366853421-1366771330=82091
Arithmetic: 1367176252-1367094161=82091
Arithmetic: 29-28=1
Arithmetic: 7-6=1
Arithmetic: 22-22=0
DU nonzero total 1366771330 -> 1366853421 (+82091). All-phase du
total 1367094161 -> 1367176252 (+82091). Zero count 22 -> 22
(depth≤2; gone nonzero assets228, new nonzero health221/push278, status181 grew).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS230 audit PRESENT 34493 at probe, logs 10, scratch ABSENT at census snapshot; snapshot-or-absent recorded, sibling may churn after. TMPIMAGE240 audit PRESENT at probe (20099 B, logs 6, scratch ABSENT). Release204 audit PRESENT 30692, health221 PRESENT 20204, devsess42 PRESENT 20015 at probe; status181 ABSENT at probe; hangsynth165 ABSENT at probe; assets230 PRESENT at probe; push278 ABSENT at probe. No endprobe-added dirs in scan snapshot (29); census end 29.
Briefed-ACTIVE absent dirs at scan: tmp/phase-release204, tmp/phase-hangsynth165, tmp/phase-assets230, tmp/phase-devsess42 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status181, tmp/phase-health221, tmp/phase-push278.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T10:01:39+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.759h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 2.827h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.128h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.376h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.064h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 11.920h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 10.416h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.034h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.034h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.033h) |
| tmp/phase-health221 | 23437 | 23437 | 2 | 2026-12-12T10:01:39+02:00 | 2026-12-12T10:01:39+02:00 | ACTIVE briefed nonzero (<24h, 0.000h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.033h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 14.315h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.027h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.028h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 11.027h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 10.420h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.680h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.578h) |
| tmp/phase-push278 | 1641 | 1641 | 1 | 2026-12-12T10:00:11+02:00 | 2026-12-12T10:00:11+02:00 | ACTIVE briefed nonzero (<24h, 0.025h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.979h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.979h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.978h) |
| tmp/phase-status181 | 66179 | 66179 | 3 | 2026-12-12T10:01:23+02:00 | 2026-12-12T10:01:23+02:00 | ACTIVE briefed nonzero (<24h, 0.004h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.978h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.191h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.578h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.678h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.988h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release204, tmp/phase-hangsynth165, tmp/phase-assets230, tmp/phase-devsess42 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status181, tmp/phase-health221, tmp/phase-push278.
Endprobe churn: scan 29 -> census end 29 (no change at probe).
ASSETS230 sibling audit PRESENT 34493 at probe (logs 10, scratch ABSENT at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
 3 of 7 briefed slots excl. own at snapshot scan; census end 29 excl. own).
Nonzero depth≤2 total 7706397 B; nonzero `du -sb` total
1366853421 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367176252 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (14.937h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (14.315h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(12.080h old); touch newest 2026-12-11T19:50:13+02:00 (14.191h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T10:01:39+02:00. All `du -sb` rc0, no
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
(0 B on either measure). Nothing deleted this lane.

## Updated reclaim timing spec (no deletion — coordinator decides)

Carried from TMPIMAGE240/TMPIMAGE239/TMPRECLAIM1, re-timed live
at probe 2026-12-12T10:01:39+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE240 tokens
(untouched vs TMPIMAGE240); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 10.416 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 11.920 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 10.420 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T10:01:39+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 10.416h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 11.920h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 10.420h remaining). Live depth≤2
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
status181/release204/hangsynth165/health221/assets230/devsess42/push278/tmpimage241 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE240 hours 10.491/11.995/10.495 at its probe, TMPIMAGE239 hours 10.521/12.025/10.525 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage241.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7706397,
NONZERO_TOTAL_BYTES_DU 1366853421, ALL_PHASE_DU_TOTAL 1367176252,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 10.416/11.920/10.420,
prior 10.491/11.995/10.495,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status181
tmp/phase-release204 tmp/phase-hangsynth165
tmp/phase-health221 tmp/phase-assets230
tmp/phase-devsess42 tmp/phase-push278
tmp/phase-tmpimage241
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health221
tmp/phase-push278 tmp/phase-assets228
tmp/stockxbl/xbl.elf,
delta arithmetic 7706397-7624306=82091,
1366853421-1366771330=82091, 1367176252-1367094161=82091,
29-28=1, 7-6=1, 22-22=0,
7354912768, 7370719232, 7358038016,
-15806464, -12316672, -12681216, 82091, 20099, 20204, 20015, 34493, 30692, 23437, 1641, 66179, 25078, 60067, 3054, 6112, 14.937, 14.315, 14.191, 12.080,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage241-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage241/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage241-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage241-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage241-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage241-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage241.py`,
`logs/phase-tmpimage241-*.log`.
