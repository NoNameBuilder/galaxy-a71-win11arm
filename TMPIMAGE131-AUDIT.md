# TMPIMAGE131 audit — `tmp/phase-*` census #131 (REPORT ONLY)

Lane TMPIMAGE131. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage131/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage131-*.log`.
Harness: `scripts/test-tmpimage131.py`.

Sources read: `TMPIMAGE130-AUDIT.md` (30 dirs excl. own, 8 nonzero
7669418 B depth≤2 prior comparable 7669418 / 1366816442 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.191h /
drivers2 15.696h / pack10 14.195h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS128-AUDIT.md` sibling
snapshot-or-absent (PRESENT 38050 B at census probe this lane,
logs 3 at probe / 4 at endprobe, scratch PRESENT at probe; see below).
Primary evidence: `logs/phase-tmpimage131-census.log` (probe
2026-12-12T06:16:52+02:00, cutoff 2026-12-11T06:16:52+02:00;
end listdir re-check in same log 2026-12-12T06:16:53+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status108 audit PRESENT 43976 logs 5 scratch ABSENT;
release108 audit PRESENT 27718 logs 2 scratch ABSENT;
hangsynth100 audit ABSENT logs 7 scratch ABSENT;
health135 audit PRESENT 23193 logs 18 scratch ABSENT;
assets128 audit PRESENT 38050 logs 3 scratch PRESENT;
stocksess21 audit PRESENT 13906 logs 5 scratch ABSENT;
push200 audit ABSENT logs 0 scratch PRESENT;
tmpimage131 audit ABSENT logs 1 scratch PRESENT (own).
ACTIVE_NAMES phase-status108 phase-release108 phase-hangsynth100 phase-health135 phase-assets128 phase-stocksess21 phase-push200 phase-tmpimage131.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
2 of 7 briefed excl. own (status108 no dir at snapshot;
release108 no dir at snapshot;
hangsynth100 no dir at snapshot;
health135 no dir at snapshot;
assets128 present 19445 B;
stocksess21 no dir at snapshot;
push200 present 25236 B).
Own `phase-tmpimage131` excluded from counts.
Churn TMPIMAGE130 probe (06:15:08) -> this probe scan (06:16:52):
`phase-assets128` 19445 B, `phase-health136` 2538 B, `phase-push200` 25236 B, `phase-stockready21` 0 B dirs new vs TMPIMAGE130 census;
`phase-assets127` 2589 B, `phase-hangsynth100` 42664 B, `phase-health135` 3698 B, `phase-release107` 0 B, `phase-status108` 5327 B gone vs TMPIMAGE130 census;
guard trio + ipa + muperfect unchanged;
ASSETS128 audit PRESENT 38050 at probe (logs 3 at probe / 4 at endprobe, scratch PRESENT at scan; sibling snapshot-or-absent, may churn after probe — churn indeed after endprobe, snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:16:52 -> 06:16:53: no dir new/gone (29 -> 29 excl. own, listdir only);
sibling snapshots unchanged at endprobe except assets128 logs 3 -> 4 (census log ENDSIBLING lines).

Disk watch: census-live DF_FREE_LIVE 8050077696 at probe
(census log). TMPIMAGE130 probe token 8066498560, TMPIMAGE129 probe token 8061521920, TMPIMAGE128 probe token 8076046336, TMPIMAGE127 probe token 8074383360, TMPIMAGE126 probe token 8082350080, TMPIMAGE125 probe token 8081694720, TMPIMAGE124 probe token 8093765632, TMPIMAGE123 probe token 8096612352, TMPIMAGE122 probe token 8106909696, TMPIMAGE121 probe token 8102637568, TMPIMAGE120 probe token 8110161920, ASSETS118 start token 8110493696, ASSETS118 end token 8109654016, TMPIMAGE119 probe token 8118411264, ASSETS117 start token 8114003968, ASSETS117 end token 8113778688, ASSETS120 start token 8099696640, ASSETS120 end token 8097738752, ASSETS121 start token 8090972160, ASSETS121 end token 8092643328, ASSETS122 start token 8083636224, ASSETS122 end token 8082812928 carried here in arithmetic.
Arithmetic: 8050077696-8066498560=-16420864
Arithmetic: 8050077696-8061521920=-11444224
Arithmetic: 8050077696-8076046336=-25968640
Arithmetic: 8050077696-8074383360=-24305664
Arithmetic: 8050077696-8082350080=-32272384
Arithmetic: 8050077696-8081694720=-31617024
Arithmetic: 8050077696-8093765632=-43687936
Arithmetic: 8050077696-8096612352=-46534656
Arithmetic: 8050077696-8106909696=-56832000
Arithmetic: 8050077696-8102637568=-52559872
Arithmetic: 8050077696-8110161920=-60084224
Arithmetic: 8050077696-8110493696=-60416000
Arithmetic: 8050077696-8109654016=-59576320
Arithmetic: 8050077696-8118411264=-68333568
Arithmetic: 8050077696-8114003968=-63926272
Arithmetic: 8050077696-8113778688=-63700992
Arithmetic: 8050077696-8099696640=-49618944
Arithmetic: 8050077696-8097738752=-47661056
Arithmetic: 8050077696-8090972160=-40894464
Arithmetic: 8050077696-8092643328=-42565632
Arithmetic: 8050077696-8083636224=-33558528
Arithmetic: 8050077696-8082812928=-32735232
Live free below TMPIMAGE130 probe by 16420864 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8050077696 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7662359
- NONZERO_TOTAL_BYTES_DU 1366809383
- ALL_PHASE_DU_TOTAL 1367132214
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8050077696

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-130 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2, and non-briefed `phase-stockready21` 0 B).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts (this probe: phase-flash-pit.txt, phase-mcfgint-validate.txt, phase-push42-tree.txt). Own scratch `phase-tmpimage131` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status108/release108/hangsynth100/health135/assets128/stocksess21/push200 + own — present as dir at snapshot: 2 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-health136, phase-stockready21, not briefed ACTIVE this lane; phase-assets128/push200 briefed ACTIVE and present; phase-status108/release108/hangsynth100/health135/stocksess21 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE130

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE130:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE130 census snapshot: `phase-assets127` 2589, `phase-hangsynth100` 42664, `phase-health135` 3698, `phase-release107` 0, `phase-status108` 5327.
New at census snapshot scan: `phase-assets128` 19445, `phase-health136` 2538, `phase-push200` 25236, `phase-stockready21` 0.
Phase dirs excl. own 30 -> 29 (-1; +4 new -5 gone = -1; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7669418 -> 7662359 (-7059; gone nonzero -54278,
new nonzero +47219,
net -7059).
Arithmetic: 7662359-7669418=-7059
Arithmetic: 1366809383-1366816442=-7059
Arithmetic: 1367132214-1367139273=-7059
Arithmetic: 29-30=-1
Arithmetic: 7-8=-1
Arithmetic: 22-22=0
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 7615140+47219=7662359
Arithmetic: 1366762164+47219=1366809383
Arithmetic: 1366809383+322831=1367132214
Arithmetic: 2589+42664+3698+5327=54278
Arithmetic: 19445+2538+25236=47219
Arithmetic: 47219-54278=-7059
Arithmetic: -54278+47219=-7059
DU nonzero total 1366816442 -> 1366809383 (-7059). All-phase du
total 1367139273 -> 1367132214 (-7059). Zero count 22 -> 22
(depth≤2; gone nonzero assets127/hangsynth100/health135/status108 + zero release107, new nonzero assets128/health136/push200 + zero stockready21).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS128 audit grew after probe (38050 B at probe, larger after census) and assets128 logs 3 -> 4 at endprobe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:16:52. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets128 | 19445 | 19445 | 2 | 2026-12-12T06:16:28+02:00 | 2026-12-12T06:16:48+02:00 | ACTIVE (briefed) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.667h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.162h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health136 | 2538 | 2538 | 1 | 2026-12-12T06:16:25+02:00 | 2026-12-12T06:16:25+02:00 | ACTIVE-UNKNOWN (<24h, not briefed) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.568h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.166h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push200 | 25236 | 25236 | 11 | 2026-12-12T06:16:51+02:00 | 2026-12-12T06:16:53+02:00 | ACTIVE (briefed) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-stockready21 | 0 | 0 | 0 | 2026-12-12T06:16:51+02:00 | 2026-12-12T06:16:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status108, tmp/phase-release108, tmp/phase-hangsynth100, tmp/phase-health135, tmp/phase-stocksess21 no dir at snapshot scan.
Endprobe churn: no dir new/gone 29 -> 29 excl. own (listdir only); sibling snapshots unchanged except assets128 logs 3 -> 4.
ASSETS128 sibling audit PRESENT 38050 at probe (logs 3 at probe / 4 at endprobe, scratch PRESENT at scan); snapshot-or-absent recorded, sibling may churn after (did).

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
2 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7662359 B; nonzero `du -sb` total
1366809383 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367132214 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.190h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.568h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.333h old); touch newest 2026-12-11T19:50:13+02:00 (10.444h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:16:52+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE130/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 06:16:52 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE130 tokens
(untouched vs TMPIMAGE130); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.162 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.667 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.166 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:16:52+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.162h remaining, 14h09m45s),
before 2026-12-12T21:56:52+02:00 (drivers2, 15.667h remaining, 15h40m00s), and before
2026-12-12T20:26:51+02:00 (pack10, 14.166h remaining, 14h09m59s). Live depth≤2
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
status108/release108/hangsynth100/health135/assets128/stocksess21/push200/tmpimage131 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE130 hours 14.191/15.696/14.195 at
its probe, TMPIMAGE129 hours 14.215/15.719/14.219 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage131.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7662359,
NONZERO_TOTAL_BYTES_DU 1366809383, ALL_PHASE_DU_TOTAL 1367132214,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.162/15.667/14.166,
prior 14.191/15.696/14.195,
prior 14.215/15.719/14.219,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status108
tmp/phase-release108 tmp/phase-hangsynth100
tmp/phase-health135 tmp/phase-assets128
tmp/phase-stocksess21 tmp/phase-push200
tmp/phase-tmpimage131 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets127
tmp/phase-health135 tmp/phase-release107
tmp/phase-status108 tmp/phase-health136
tmp/phase-stockready21 tmp/stockxbl/xbl.elf,
delta arithmetic 7662359-7669418=-7059,
1366809383-1366816442=-7059, 1367132214-1367139273=-7059,
29-30=-1, 7-8=-1, 22-22=0,
8050077696, 8066498560, 8061521920, 8076046336, 8074383360, 8082350080, 8081694720, 8093765632, 8096612352, 8106909696, 8102637568, 8110161920, 8110493696, 8109654016, 8118411264, 8114003968, 8113778688, 8099696640, 8097738752, 8090972160, 8092643328, 8083636224, 8082812928,
19445, 2538, 25236, 2589, 42664, 3698, 5327, 47219, 54278, -7059, -16420864, -11444224, -25968640, -24305664, -32272384, -31617024, -43687936, -46534656, -56832000, -52559872, -60084224, -60416000, -59576320, -68333568, -63926272, -63700992, -49618944, -47661056, -40894464, -42565632, -33558528, -32735232, 10.568, 10.444, 8.333, 11.190,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage131-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage131/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage131-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage131-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage131-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage131-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage131.py`,
`logs/phase-tmpimage131-*.log`.
