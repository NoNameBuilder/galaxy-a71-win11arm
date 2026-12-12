# TMPIMAGE130 audit — `tmp/phase-*` census #130 (REPORT ONLY)

Lane TMPIMAGE130. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage130/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage130-*.log`.
Harness: `scripts/test-tmpimage130.py`.

Sources read: `TMPIMAGE129-AUDIT.md` (29 dirs excl. own, 8 nonzero
7669418 B depth≤2 prior comparable 7682059 / 1366829083 B du at its snapshot, 21 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.215h /
drivers2 15.719h / pack10 14.219h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS127-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe this lane,
logs 3 at probe, scratch PRESENT at probe; see below).
Primary evidence: `logs/phase-tmpimage130-census.log` (probe
2026-12-12T06:15:08+02:00, cutoff 2026-12-11T06:15:08+02:00;
end listdir re-check in same log 2026-12-12T06:15:09+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status108 audit ABSENT logs 1 scratch PRESENT;
release107 audit PRESENT 26744 logs 1 scratch PRESENT;
hangsynth100 audit ABSENT logs 1 scratch PRESENT;
health135 audit ABSENT logs 15 scratch PRESENT;
assets127 audit ABSENT logs 3 scratch PRESENT;
stockready20 audit PRESENT 10359 logs 5 scratch ABSENT;
push199 audit PRESENT 4541 logs 4 scratch ABSENT;
tmpimage130 audit ABSENT logs 1 scratch PRESENT (own).
ACTIVE_NAMES phase-status108 phase-release107 phase-hangsynth100 phase-health135 phase-assets127 phase-stockready20 phase-push199 phase-tmpimage130.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
5 of 7 briefed excl. own (status108 present 5327 B;
release107 present 0 B;
hangsynth100 present 42664 B;
health135 present 3698 B;
assets127 present 2589 B;
stockready20 no dir at snapshot;
push199 no dir at snapshot).
Own `phase-tmpimage130` excluded from counts.
Churn TMPIMAGE129 probe (06:13:44) -> this probe scan (06:15:08):
`phase-assets127` 2589 B, `phase-hangsynth100` 42664 B, `phase-health135` 3698 B, `phase-release107` 0 B, `phase-status108` 5327 B dirs new vs TMPIMAGE129 census;
`phase-assets126` 33016 B, `phase-health134` 24111 B, `phase-push199` 5286 B, `phase-release106` 4506 B gone vs TMPIMAGE129 census;
guard trio + ipa + muperfect unchanged;
ASSETS127 audit ABSENT at probe (logs 3 at probe, scratch PRESENT at scan; sibling snapshot-or-absent, may churn after).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:15:08 -> 06:15:09: no dir new/gone (30 -> 30 excl. own, listdir only);
sibling snapshots unchanged at endprobe (census log ENDSIBLING lines).

Disk watch: census-live DF_FREE_LIVE 8066498560 at probe
(census log). TMPIMAGE129 probe token 8061521920, TMPIMAGE128 probe token 8076046336, TMPIMAGE127 probe token 8074383360, TMPIMAGE126 probe token 8082350080, TMPIMAGE125 probe token 8081694720, TMPIMAGE124 probe token 8093765632, TMPIMAGE123 probe token 8096612352, TMPIMAGE122 probe token 8106909696, TMPIMAGE121 probe token 8102637568, TMPIMAGE120 probe token 8110161920, ASSETS118 start token 8110493696, ASSETS118 end token 8109654016, TMPIMAGE119 probe token 8118411264, ASSETS117 start token 8114003968, ASSETS117 end token 8113778688, ASSETS120 start token 8099696640, ASSETS120 end token 8097738752, ASSETS121 start token 8090972160, ASSETS121 end token 8092643328, ASSETS122 start token 8083636224, ASSETS122 end token 8082812928 carried here in arithmetic.
Arithmetic: 8066498560-8061521920=4976640
Arithmetic: 8066498560-8076046336=-9547776
Arithmetic: 8066498560-8074383360=-7884800
Arithmetic: 8066498560-8082350080=-15851520
Arithmetic: 8066498560-8081694720=-15196160
Arithmetic: 8066498560-8093765632=-27267072
Arithmetic: 8066498560-8096612352=-30113792
Arithmetic: 8066498560-8106909696=-40411136
Arithmetic: 8066498560-8102637568=-36139008
Arithmetic: 8066498560-8110161920=-43663360
Arithmetic: 8066498560-8110493696=-43995136
Arithmetic: 8066498560-8109654016=-43155456
Arithmetic: 8066498560-8118411264=-51912704
Arithmetic: 8066498560-8114003968=-47505408
Arithmetic: 8066498560-8113778688=-47280128
Arithmetic: 8066498560-8099696640=-33198080
Arithmetic: 8066498560-8097738752=-31240192
Arithmetic: 8066498560-8090972160=-24473600
Arithmetic: 8066498560-8092643328=-26144768
Arithmetic: 8066498560-8083636224=-17137664
Arithmetic: 8066498560-8082812928=-16314368
Live free above TMPIMAGE129 probe by 4976640 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8066498560 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 8
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7669418
- NONZERO_TOTAL_BYTES_DU 1366816442
- ALL_PHASE_DU_TOTAL 1367139273
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8066498560

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-129 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2, and briefed-ACTIVE `phase-release107` 0 B).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts (this probe: phase-flash-pit.txt, phase-mcfgint-validate.txt, phase-push42-tree.txt). Own scratch `phase-tmpimage130` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status108/release107/hangsynth100/health135/assets127/stockready20/push199 + own — present as dir at snapshot: 5 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-status108/release107/hangsynth100/health135/assets127 briefed ACTIVE and present; phase-stockready20/push199 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE129

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE129:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE129 census snapshot: `phase-assets126` 33016, `phase-health134` 24111, `phase-push199` 5286, `phase-release106` 4506.
New at census snapshot scan: `phase-assets127` 2589, `phase-hangsynth100` 42664, `phase-health135` 3698, `phase-release107` 0, `phase-status108` 5327.
Phase dirs excl. own 29 -> 30 (+1; +5 new -4 gone = 1; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7682059 -> 7669418 (-12641; gone nonzero -66919,
new nonzero +54278,
net -12641).
Arithmetic: 7669418-7682059=-12641
Arithmetic: 1366816442-1366829083=-12641
Arithmetic: 1367139273-1367151914=-12641
Arithmetic: 30-29=1
Arithmetic: 8-8=0
Arithmetic: 22-21=1
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 7615140+54278=7669418
Arithmetic: 1366762164+54278=1366816442
Arithmetic: 1366816442+322831=1367139273
Arithmetic: 33016+24111+5286+4506=66919
Arithmetic: 2589+42664+3698+5327=54278
Arithmetic: 54278-66919=-12641
Arithmetic: -66919+54278=-12641
DU nonzero total 1366829083 -> 1366816442 (-12641). All-phase du
total 1367151914 -> 1367139273 (-12641). Zero count 21 -> 22
(depth≤2; gone nonzero assets126/health134/push199/release106, new nonzero assets127/hangsynth100/health135/status108, new zero release107).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:15:08. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets127 | 2589 | 2589 | 1 | 2026-12-12T06:14:24+02:00 | 2026-12-12T06:14:24+02:00 | ACTIVE (briefed) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.696h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.191h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth100 | 42664 | 42664 | 1 | 2026-12-12T06:15:04+02:00 | 2026-12-12T06:15:04+02:00 | ACTIVE (briefed) |
| tmp/phase-health135 | 3698 | 3698 | 1 | 2026-12-12T06:14:13+02:00 | 2026-12-12T06:14:13+02:00 | ACTIVE (briefed) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.539h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.195h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-release107 | 0 | 0 | 0 | 2026-12-12T06:15:07+02:00 | 2026-12-12T06:15:07+02:00 | ACTIVE (briefed) ZERO depth≤2 |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status108 | 5327 | 5327 | 1 | 2026-12-12T06:14:11+02:00 | 2026-12-12T06:14:11+02:00 | ACTIVE (briefed) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-stockready20, tmp/phase-push199 no dir at snapshot scan.
Endprobe churn: no dir new/gone 30 -> 30 excl. own (listdir only); sibling snapshots unchanged.
ASSETS127 sibling audit ABSENT at probe (logs 3 at probe / 3 at endprobe, scratch PRESENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
5 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7669418 B; nonzero `du -sb` total
1366816442 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367139273 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.162h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.539h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.304h old); touch newest 2026-12-11T19:50:13+02:00 (10.415h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:15:08+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE129/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 06:15:08 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE129 tokens
(untouched vs TMPIMAGE129); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.191 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.696 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.195 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:15:08+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.191h), before
2026-12-12T21:56:52+02:00 (drivers2, 15.696h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.195h). Live depth≤2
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
status108/release107/hangsynth100/health135/assets127/stockready20/push199/tmpimage130 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE129 hours 14.215/15.719/14.219 at
its probe, TMPIMAGE128 hours 14.257/15.762/14.261 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage130.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7669418,
NONZERO_TOTAL_BYTES_DU 1366816442, ALL_PHASE_DU_TOTAL 1367139273,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.191/15.696/14.195,
prior 14.215/15.719/14.219,
prior 14.257/15.762/14.261,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status108
tmp/phase-release107 tmp/phase-hangsynth100
tmp/phase-health135 tmp/phase-assets127
tmp/phase-stockready20 tmp/phase-push199
tmp/phase-tmpimage130 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets126
tmp/phase-health134 tmp/phase-push199
tmp/phase-release106 tmp/stockxbl/xbl.elf,
delta arithmetic 7669418-7682059=-12641,
1366816442-1366829083=-12641, 1367139273-1367151914=-12641,
30-29=1, 8-8=0, 22-21=1,
8066498560, 8061521920, 8076046336, 8074383360, 8082350080, 8081694720, 8093765632, 8096612352, 8106909696, 8102637568, 8110161920, 8110493696, 8109654016, 8118411264, 8114003968, 8113778688, 8099696640, 8097738752, 8090972160, 8092643328, 8083636224, 8082812928,
2589, 42664, 3698, 5327, 33016, 24111, 5286, 4506, 54278, 66919, -12641, 4976640, -9547776, -7884800, -15851520, -15196160, -27267072, -30113792, -40411136, -36139008, -43663360, -43995136, -43155456, -51912704, -47505408, -47280128, -33198080, -31240192, -24473600, -26144768, -17137664, -16314368, 10.539, 10.415, 8.304, 11.162,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage130-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage130/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage130-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage130-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage130-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage130-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage130.py`,
`logs/phase-tmpimage130-*.log`.
