# TMPIMAGE132 audit — `tmp/phase-*` census #132 (REPORT ONLY)

Lane TMPIMAGE132. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage132/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage132-*.log`.
Harness: `scripts/test-tmpimage132.py`.

Sources read: `TMPIMAGE131-AUDIT.md` (29 dirs excl. own, 7 nonzero
7662359 B depth≤2 prior comparable 7669418 / 1366809383 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.162h /
drivers2 15.667h / pack10 14.166h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS129-AUDIT.md` sibling
snapshot-or-absent (PRESENT 38396 B at census probe this lane,
logs 3 at probe / 3 at endprobe, scratch PRESENT at probe; see below).
Primary evidence: `logs/phase-tmpimage132-census.log` (probe
2026-12-12T06:19:39+02:00, cutoff 2026-12-11T06:19:39+02:00;
end listdir re-check in same log 2026-12-12T06:19:41+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status109 audit PRESENT 46177 logs 1 scratch ABSENT;
release109 audit PRESENT 27745 logs 1 scratch PRESENT;
hangsynth101 audit ABSENT logs 6 scratch ABSENT;
health137 audit PRESENT 25734 logs 16 scratch PRESENT;
assets129 audit PRESENT 38396 logs 3 scratch PRESENT;
stocksess22 audit PRESENT 14218 logs 5 scratch ABSENT;
push201 audit ABSENT logs 1 scratch PRESENT;
tmpimage132 audit ABSENT logs 1 scratch PRESENT (own).
ACTIVE_NAMES phase-status109 phase-release109 phase-hangsynth101 phase-health137 phase-assets129 phase-stocksess22 phase-push201 phase-tmpimage132.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed excl. own (status109 no dir at snapshot;
release109 present 0 B;
hangsynth101 no dir at snapshot;
health137 present 0 B;
assets129 present 34181 B;
stocksess22 no dir at snapshot;
push201 present 0 B).
Own `phase-tmpimage132` excluded from counts.
Churn TMPIMAGE131 probe (06:16:52) -> this probe scan (06:19:39):
`phase-assets129` 34181 B, `phase-devsess22` 4126 B, `phase-health137` 0 B, `phase-push201` 0 B, `phase-release109` 0 B dirs new vs TMPIMAGE131 census;
`phase-assets128` 19445 B, `phase-health136` 2538 B, `phase-push200` 25236 B, `phase-stockready21` 0 B gone vs TMPIMAGE131 census;
guard trio + ipa + muperfect unchanged;
ASSETS129 audit PRESENT 38396 at probe (logs 3 at probe / 3 at endprobe, scratch PRESENT at scan; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:19:39 -> 06:19:41: no dir new/gone (30 -> 30 excl. own, listdir only);
sibling snapshots unchanged at endprobe (census log ENDSIBLING lines).

Disk watch: census-live DF_FREE_LIVE 8042741760 at probe
(census log). TMPIMAGE131 probe token 8050077696, TMPIMAGE130 probe token 8066498560, TMPIMAGE129 probe token 8061521920, TMPIMAGE128 probe token 8076046336, TMPIMAGE127 probe token 8074383360, TMPIMAGE126 probe token 8082350080, TMPIMAGE125 probe token 8081694720, TMPIMAGE124 probe token 8093765632, TMPIMAGE123 probe token 8096612352, TMPIMAGE122 probe token 8106909696, TMPIMAGE121 probe token 8102637568, TMPIMAGE120 probe token 8110161920, ASSETS118 start token 8110493696, ASSETS118 end token 8109654016, TMPIMAGE119 probe token 8118411264, ASSETS117 start token 8114003968, ASSETS117 end token 8113778688, ASSETS120 start token 8099696640, ASSETS120 end token 8097738752, ASSETS121 start token 8090972160, ASSETS121 end token 8092643328, ASSETS122 start token 8083636224, ASSETS122 end token 8082812928 carried here in arithmetic.
Arithmetic: 8042741760-8050077696=-7335936
Arithmetic: 8042741760-8066498560=-23756800
Arithmetic: 8042741760-8061521920=-18780160
Arithmetic: 8042741760-8076046336=-33304576
Arithmetic: 8042741760-8074383360=-31641600
Arithmetic: 8042741760-8082350080=-39608320
Arithmetic: 8042741760-8081694720=-38952960
Arithmetic: 8042741760-8093765632=-51023872
Arithmetic: 8042741760-8096612352=-53870592
Arithmetic: 8042741760-8106909696=-64167936
Arithmetic: 8042741760-8102637568=-59895808
Arithmetic: 8042741760-8110161920=-67420160
Arithmetic: 8042741760-8110493696=-67751936
Arithmetic: 8042741760-8109654016=-66912256
Arithmetic: 8042741760-8118411264=-75669504
Arithmetic: 8042741760-8114003968=-71262208
Arithmetic: 8042741760-8113778688=-71036928
Arithmetic: 8042741760-8099696640=-56954880
Arithmetic: 8042741760-8097738752=-54996992
Arithmetic: 8042741760-8090972160=-48230400
Arithmetic: 8042741760-8092643328=-49901568
Arithmetic: 8042741760-8083636224=-40894464
Arithmetic: 8042741760-8082812928=-40071168
Live free below TMPIMAGE131 probe by 7335936 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8042741760 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7653447
- NONZERO_TOTAL_BYTES_DU 1366800471
- ALL_PHASE_DU_TOTAL 1367123302
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8042741760

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-131 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2, and briefed `phase-health137` 0 B, `phase-push201` 0 B,
`phase-release109` 0 B).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts (this probe: phase-flash-pit.txt, phase-mcfgint-validate.txt, phase-push42-tree.txt). Own scratch `phase-tmpimage132` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status109/release109/hangsynth101/health137/assets129/stocksess22/push201 + own — present as dir at snapshot: 4 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-devsess22, not briefed ACTIVE this lane; phase-assets129/health137/push201/release109 briefed ACTIVE and present; phase-status109/hangsynth101/stocksess22 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE131

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE131:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE131 census snapshot: `phase-assets128` 19445, `phase-health136` 2538, `phase-push200` 25236, `phase-stockready21` 0.
New at census snapshot scan: `phase-assets129` 34181, `phase-devsess22` 4126, `phase-health137` 0, `phase-push201` 0, `phase-release109` 0.
Phase dirs excl. own 29 -> 30 (+1; +5 new -4 gone = +1; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7662359 -> 7653447 (-8912; gone nonzero -47219,
new nonzero +38307,
net -8912).
Arithmetic: 7653447-7662359=-8912
Arithmetic: 1366800471-1366809383=-8912
Arithmetic: 1367123302-1367132214=-8912
Arithmetic: 30-29=1
Arithmetic: 6-7=-1
Arithmetic: 24-22=2
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 7615140+38307=7653447
Arithmetic: 1366762164+38307=1366800471
Arithmetic: 1366800471+322831=1367123302
Arithmetic: 19445+2538+25236=47219
Arithmetic: 34181+4126=38307
Arithmetic: 38307-47219=-8912
Arithmetic: -47219+38307=-8912
DU nonzero total 1366809383 -> 1366800471 (-8912). All-phase du
total 1367132214 -> 1367123302 (-8912). Zero count 22 -> 24
(depth≤2; gone nonzero assets128/health136/push200 + zero stockready21, new nonzero assets129/devsess22 + zero health137/push201/release109).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS129 audit PRESENT 38396 at probe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:19:39. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets129 | 34181 | 34181 | 2 | 2026-12-12T06:19:10+02:00 | 2026-12-12T06:19:10+02:00 | ACTIVE (briefed) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-devsess22 | 4126 | 4126 | 1 | 2026-12-12T06:19:27+02:00 | 2026-12-12T06:19:27+02:00 | ACTIVE-UNKNOWN (<24h, not briefed) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.620h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.116h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health137 | 0 | 0 | 0 | 2026-12-12T06:18:02+02:00 | 2026-12-12T06:18:02+02:00 | ACTIVE (briefed, ZERO depth≤2) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.615h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.120h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push201 | 0 | 0 | 0 | 2026-12-12T06:18:46+02:00 | 2026-12-12T06:18:46+02:00 | ACTIVE (briefed, ZERO depth≤2) |
| tmp/phase-release109 | 0 | 0 | 0 | 2026-12-12T06:17:52+02:00 | 2026-12-12T06:17:52+02:00 | ACTIVE (briefed, ZERO depth≤2) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status109, tmp/phase-hangsynth101, tmp/phase-stocksess22 no dir at snapshot scan.
Endprobe churn: no dir new/gone 30 -> 30 excl. own (listdir only); sibling snapshots unchanged.
ASSETS129 sibling audit PRESENT 38396 at probe (logs 3 at probe / 3 at endprobe, scratch PRESENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
4 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7653447 B; nonzero `du -sb` total
1366800471 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367123302 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.237h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.615h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.380h old); touch newest 2026-12-11T19:50:13+02:00 (10.491h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:19:39+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE131/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 06:19:39 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE131 tokens
(untouched vs TMPIMAGE131); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.116 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.620 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.120 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:19:39+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.116h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 15.620h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 14.120h remaining). Live depth≤2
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
status109/release109/hangsynth101/health137/assets129/stocksess22/push201/tmpimage132 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE131 hours 14.162/15.667/14.166 at
its probe, TMPIMAGE130 hours 14.191/15.696/14.195 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage132.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7653447,
NONZERO_TOTAL_BYTES_DU 1366800471, ALL_PHASE_DU_TOTAL 1367123302,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.116/15.620/14.120,
prior 14.162/15.667/14.166,
prior 14.191/15.696/14.195,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status109
tmp/phase-release109 tmp/phase-hangsynth101
tmp/phase-health137 tmp/phase-assets129
tmp/phase-stocksess22 tmp/phase-push201
tmp/phase-tmpimage132 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets128
tmp/phase-health136 tmp/phase-push200
tmp/phase-stockready21 tmp/phase-devsess22
tmp/stockxbl/xbl.elf,
delta arithmetic 7653447-7662359=-8912,
1366800471-1366809383=-8912, 1367123302-1367132214=-8912,
30-29=1, 6-7=-1, 24-22=2,
8042741760, 8050077696, 8066498560, 8061521920, 8076046336, 8074383360, 8082350080, 8081694720, 8093765632, 8096612352, 8106909696, 8102637568, 8110161920, 8110493696, 8109654016, 8118411264, 8114003968, 8113778688, 8099696640, 8097738752, 8090972160, 8092643328, 8083636224, 8082812928,
19445, 2538, 25236, 34181, 4126, 38307, 47219, -8912, -7335936, -23756800, -18780160, -33304576, -31641600, -39608320, -38952960, -51023872, -53870592, -64167936, -59895808, -67420160, -67751936, -66912256, -75669504, -71262208, -71036928, -56954880, -54996992, -48230400, -49901568, -40894464, -40071168, 10.615, 10.491, 8.380, 11.237,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage132-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage132/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage132-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage132-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage132-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage132-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage132.py`,
`logs/phase-tmpimage132-*.log`.
