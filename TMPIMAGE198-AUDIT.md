# TMPIMAGE198 audit — `tmp/phase-*` census #198 (REPORT ONLY)

Lane TMPIMAGE198. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage198/` (census script, removed
at end, verified absent; project scratch ABSENT at endprobe).
Logs: `logs/phase-tmpimage198-*.log`.
Harness: `scripts/test-tmpimage198.py`.

Sources read: `TMPIMAGE197-AUDIT.md` (29 dirs excl. own, 6 nonzero
 7632380 B depth≤2 / 1366779404 B du, 23 zero, stale 0,
 stockxbl keeper 4194304 B; HOLD trio fd10 12.212h /
 drivers2 13.716h / pack10 12.216h remaining then at
 2026-12-12T08:13:55+02:00 probe, crossings TODAY
 2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
 drivers2 / 2026-12-12T20:26:51+02:00 pack10,
 conditional 1366644356 B), `ASSETS191-AUDIT.md` sibling
 snapshot-or-absent (ABSENT at probe 0 B, logs 3, scratch PRESENT, ABSENT at endprobe 0 B, logs 3, scratch PRESENT; see below).
Primary evidence: `logs/phase-tmpimage198-census.log` (probe
 2026-12-12T08:15:36+02:00, cutoff 2026-12-11T08:15:36+02:00;
 end listdir re-check in same log 2026-12-12T08:15:37+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status153 audit PRESENT 51324 logs 2 scratch PRESENT;
release167 audit PRESENT 30526 logs 5 scratch ABSENT;
hangsynth140 audit ABSENT logs 6 scratch ABSENT;
health186 audit ABSENT logs 0 scratch ABSENT;
assets191 audit ABSENT logs 3 scratch PRESENT;
devsess34 audit ABSENT logs 2 scratch PRESENT;
push246 audit ABSENT logs 1 scratch PRESENT;
tmpimage198 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status153 phase-release167 phase-hangsynth140 phase-health186 phase-assets191 phase-devsess34 phase-push246 phase-tmpimage198.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 4 of 7 briefed slots excl. own (assets191/devsess34/push246/status153 present; release167/hangsynth140/health186 no dir at snapshot).
Own `phase-tmpimage198` excluded from counts.
Churn TMPIMAGE197 probe (08:13:55) -> this probe scan (08:15:36):
`phase-assets190`, `phase-hangsynth140`, `phase-push245` dirs gone vs TMPIMAGE197 census;
`phase-assets191`, `phase-devsess34`, `phase-push246`, `phase-release168`, `phase-status153` dirs new at census snapshot vs TMPIMAGE197 census;
guard trio + ipa + muperfect unchanged;
ASSETS191 audit ABSENT at probe (0 B, logs 3, scratch PRESENT) and at endprobe (0 B, logs 3, scratch PRESENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 08:15:36 -> 08:15:37: dir list 31 -> 31 excl. own (+0, listdir only, no sizes);
sibling snapshots probe vs endprobe identical.
Endprobe siblings: status153 PRESENT 51324 logs 2; release167 PRESENT 30526 logs 5; hangsynth140 ABSENT logs 6; health186 ABSENT logs 0; assets191 ABSENT logs 3; devsess34 ABSENT logs 2; push246 ABSENT logs 1; tmpimage198 ABSENT logs 1.

Disk watch: census-live DF_FREE_LIVE 7644282880 at probe
(census log). TMPIMAGE197 probe token 7643394048, TMPIMAGE196 probe token 7655653376, TMPIMAGE195 probe token 7659597824, TMPIMAGE194 probe token 7668420608, TMPIMAGE193 probe token 7670980608, TMPIMAGE192 probe token 7678676992, TMPIMAGE191 probe token 7659601920, TMPIMAGE190 probe token 7688757248, TMPIMAGE189 probe token 7702106112, TMPIMAGE188 probe token 7712190464, TMPIMAGE187 probe token 7719309312, TMPIMAGE186 probe token 7721402368, TMPIMAGE185 probe token 7729848320, TMPIMAGE184 probe token 7729963008, TMPIMAGE183 probe token 7738093568, TMPIMAGE182 probe token 7739711488, TMPIMAGE181 probe token 7757783040, TMPIMAGE180 probe token 7763193856 carried here in arithmetic.
Arithmetic: 7644282880-7643394048=888832
Arithmetic: 7644282880-7655653376=-11370496
Arithmetic: 7644282880-7659597824=-15314944
Arithmetic: 7644282880-7668420608=-24137728
Arithmetic: 7644282880-7670980608=-26697728
Arithmetic: 7644282880-7678676992=-34394112
Arithmetic: 7644282880-7659601920=-15319040
Arithmetic: 7644282880-7688757248=-44474368
Arithmetic: 7644282880-7702106112=-57823232
Arithmetic: 7644282880-7712190464=-67907584
Arithmetic: 7644282880-7719309312=-75026432
Arithmetic: 7644282880-7721402368=-77119488
Arithmetic: 7644282880-7729848320=-85565440
Arithmetic: 7644282880-7729963008=-85680128
Arithmetic: 7644282880-7738093568=-93810688
Arithmetic: 7644282880-7739711488=-95428608
Arithmetic: 7644282880-7757783040=-113500160
Arithmetic: 7644282880-7763193856=-118910976
Live free vs TMPIMAGE197 probe by 888832 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7644282880 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7628005
- NONZERO_TOTAL_BYTES_DU 1366775029
- ALL_PHASE_DU_TOTAL 1367097860
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7644282880

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-197 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2, and briefed present devsess34/push246 zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage198` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status153/release167/hangsynth140/health186/assets191/devsess34/push246 + own — assets191/devsess34/push246/status153 present, release167/hangsynth140/health186 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-release168).

## Delta vs TMPIMAGE197

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE197:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE197 census scan: `phase-assets190`, `phase-hangsynth140`, `phase-push245`.
New at census snapshot scan: `phase-assets191`, `phase-devsess34`, `phase-push246`, `phase-release168`, `phase-status153`.
Changed continuing: guard/ipa/muperfect delta 0; no continuing nonzero dir size changed.
Phase dirs excl. own 29 -> 31 (+2; +5 new (assets191, devsess34, push246, release168, status153) -3 gone (assets190, hangsynth140, push245) = +2; scan snapshot 31, endprobe 31).
Depth≤2 nonzero total 7632380 -> 7628005 (-4375; gone nonzero -17240,
new nonzero +12865 (2855 (phase-assets191) + 5887 (phase-status153) + 4123 (phase-release168)),
changed continuing +0,
gone zero -1 dir (phase-hangsynth140),
new zero +2 dirs (phase-devsess34, phase-push246),
guard/ipa/muperfect delta 0,
net -4375).
Arithmetic: 7628005-7632380=-4375
Arithmetic: 1366775029-1366779404=-4375
Arithmetic: 1367097860-1367102235=-4375
Arithmetic: 31-29=2
Arithmetic: 7-6=1
Arithmetic: 24-23=1
Arithmetic: 7632380-4375=7628005
Arithmetic: 2855+5887+4123=12865
Arithmetic: 2793+14447=17240
Arithmetic: 12865-17240=-4375
Arithmetic: 11997+1668659+117808+5816676+2855+4123+5887=7628005
Arithmetic: 430722241+929689528+117808+6232587+2855+4123+5887=1366775029
Arithmetic: 1366775029+322831=1367097860
DU nonzero total 1366779404 -> 1366775029 (-4375). All-phase du
total 1367102235 -> 1367097860 (-4375). Zero count 23 -> 24
(depth≤2; gone zero hangsynth140, new zero devsess34/push246, new nonzero assets191/status153/release168, gone nonzero assets190/push245).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS191 audit ABSENT at probe and at endprobe, scratch PRESENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 08:15:36. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.992h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.060h) |
| tmp/phase-assets191 | 2855 | 2855 | 1 | 2026-12-12T08:15:12+02:00 | 2026-12-12T08:15:12+02:00 | ACTIVE briefed (<24h, 0.007h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.361h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.608h) |
| tmp/phase-devsess34 | 0 | 0 | 0 | 2026-12-12T08:15:19+02:00 | 2026-12-12T08:15:19+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.005h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.297h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.688h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.183h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.267h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.266h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.266h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.265h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.547h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.260h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.261h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.259h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.187h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.913h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.811h) |
| tmp/phase-push246 | 0 | 0 | 0 | 2026-12-12T08:14:50+02:00 | 2026-12-12T08:14:50+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.013h) |
| tmp/phase-release168 | 4123 | 4123 | 1 | 2026-12-12T08:15:34+02:00 | 2026-12-12T08:15:34+02:00 | ACTIVE-UNKNOWN (<24h, 0.001h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.211h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.211h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.211h) |
| tmp/phase-status153 | 5887 | 5887 | 1 | 2026-12-12T08:14:08+02:00 | 2026-12-12T08:14:08+02:00 | ACTIVE briefed (<24h, 0.024h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.210h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.423h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.811h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.911h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.221h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release167 tmp/phase-hangsynth140 tmp/phase-health186 no dir at snapshot scan.
Endprobe churn: +0 31 -> 31 excl. own (listdir only); sibling snapshots probe vs endprobe identical.
ASSETS191 sibling audit ABSENT at probe and at endprobe (0 B, logs 3 -> 3, scratch PRESENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 4 of 7 briefed slots excl. own at snapshot scan; endprobe 31 excl. own).
Nonzero depth≤2 total 7628005 B; nonzero `du -sb` total
 1366775029 B (fd10 + drivers2 deep trees dominate; muperfect
 du 322831 below depth2 excluded from nonzero-depth2 total —
 incl. it all-phase du total 1367097860 B). Oldest dir is
 phase-drivers2 2026-12-11T19:05:26+02:00 (13.169h old);
 oldest depth≤2 newest
 (excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.547h old);
 drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
 (10.312h old); touch newest 2026-12-11T19:50:13+02:00 (12.423h old);
 every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:15:36+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE197/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:15:36+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE197 tokens
(untouched vs TMPIMAGE197); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.183 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.688 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.187 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:15:36+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.183h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.688h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.187h remaining). Live depth≤2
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
status153/release167/hangsynth140/health186/assets191/devsess34/push246/tmpimage198 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
checkfix 20:39:06, winhostspec 21:20:57, drivers2 guard 21:56:52) —
re-census then. Prior TMPIMAGE197 hours 12.212/13.716/12.216 at its probe, TMPIMAGE196 hours 12.245/13.749/12.249, TMPIMAGE195 hours 12.282/13.786/12.286, TMPIMAGE194 hours 12.323/13.827/12.327, TMPIMAGE193 hours 12.354/13.858/12.358, TMPIMAGE192 hours 12.405/13.909/12.409, TMPIMAGE191 hours 12.441/13.945/12.445, TMPIMAGE190 hours 12.464/13.969/12.468, TMPIMAGE189 hours 12.499/14.003/12.502, TMPIMAGE188 hours 12.540/14.044/12.544, TMPIMAGE187 hours 12.565/14.069/12.569, TMPIMAGE186 hours 12.606/14.110/12.610, TMPIMAGE185 hours 12.631/14.135/12.635, TMPIMAGE184 hours 12.668/14.172/12.672, TMPIMAGE183 hours 12.696/14.200/12.700 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage198.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7628005,
NONZERO_TOTAL_BYTES_DU 1366775029, ALL_PHASE_DU_TOTAL 1367097860,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.183/13.688/12.187,
prior 12.212/13.716/12.216,
prior 12.245/13.749/12.249,
prior 12.282/13.786/12.286,
prior 12.323/13.827/12.327,
prior 12.354/13.858/12.358,
prior 12.405/13.909/12.409,
prior 12.441/13.945/12.445,
prior 12.464/13.969/12.468,
prior 12.499/14.003/12.502,
prior 12.540/14.044/12.544,
prior 12.565/14.069/12.569,
prior 12.606/14.110/12.610,
prior 12.631/14.135/12.635,
prior 12.668/14.172/12.672,
prior 12.696/14.200/12.700,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status153
tmp/phase-release167 tmp/phase-hangsynth140
tmp/phase-health186 tmp/phase-assets191
tmp/phase-devsess34 tmp/phase-push246
tmp/phase-tmpimage198
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets191 tmp/phase-status153 tmp/phase-release168
tmp/phase-assets190 tmp/phase-hangsynth140 tmp/phase-push245
tmp/stockxbl/xbl.elf,
delta arithmetic 7628005-7632380=-4375,
1366775029-1366779404=-4375, 1367097860-1367102235=-4375,
31-29=2, 7-6=1, 24-23=1,
7644282880, 7643394048, 7655653376, 7659597824, 7668420608, 7670980608, 7678676992, 7659601920, 7688757248, 7702106112, 7712190464, 7719309312, 7721402368, 7729848320, 7729963008, 7738093568, 7739711488, 7757783040, 7763193856,
888832, -4375,
13.169, 12.547, 12.423, 10.312,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage198-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage198/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage198-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage198-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage198-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage198-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage198.py`,
`logs/phase-tmpimage198-*.log`.
