# TMPIMAGE127 audit — `tmp/phase-*` census #127 (REPORT ONLY)

Lane TMPIMAGE127. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage127/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage127-*.log`.
Harness: `scripts/test-tmpimage127.py`.

Sources read: `TMPIMAGE126-AUDIT.md` (29 dirs excl. own, 6 nonzero
7684434 B depth≤2 / 1366831458 B du at its snapshot, 23 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.310h /
drivers2 15.814h / pack10 14.314h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS123-AUDIT.md` sibling
snapshot-or-absent (PRESENT 37155 B at census probe this lane,
logs 4 at probe, scratch PRESENT at probe; see below).
Primary evidence: `logs/phase-tmpimage127-census.log` (probe
2026-12-12T06:09:32+02:00, cutoff 2026-12-11T06:09:32+02:00;
end listdir re-check in same log 2026-12-12T06:09:33+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status106 audit ABSENT logs 1 scratch PRESENT;
release104 audit PRESENT 26530 logs 5 scratch ABSENT;
hangsynth98 audit ABSENT logs 1 scratch PRESENT;
health133 audit PRESENT 24468 logs 18 scratch ABSENT;
assets123 audit PRESENT 37155 logs 4 scratch PRESENT;
devsess21 audit ABSENT logs 1 scratch PRESENT;
push197 audit ABSENT logs 1 scratch PRESENT;
tmpimage127 audit ABSENT logs 1 scratch PRESENT (own).
ACTIVE_NAMES phase-status106 phase-release104 phase-hangsynth98 phase-health133 phase-assets123 phase-devsess21 phase-push197 phase-tmpimage127.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
5 of 7 briefed excl. own (status106 present 6473 B;
release104 no dir at snapshot;
hangsynth98 present 0 B;
health133 no dir at snapshot;
assets123 present 31075 B;
devsess21 present 2890 B;
push197 present 0 B).
Own `phase-tmpimage127` excluded from counts.
Churn TMPIMAGE126 probe (06:08:00) -> this probe scan (06:09:32):
`phase-assets123` 31075 B, `phase-devsess21` 2890 B, `phase-hangsynth98` 0 B, `phase-push197` 0 B, `phase-shafix70` 0 B, `phase-status106` 6473 B dirs new vs TMPIMAGE126 census;
`phase-hangsynth97` 0 B, `phase-health133` 63497 B, `phase-push196` 5797 B, `phase-status105` 0 B gone vs TMPIMAGE126 census;
guard trio + ipa + muperfect unchanged;
ASSETS123 audit PRESENT 37155 at probe (logs 4 at probe, scratch PRESENT at scan; sibling snapshot-or-absent, may churn after).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:09:32 -> 06:09:33: no dir new/gone (31 -> 31 excl. own, listdir only);
sibling snapshots unchanged at endprobe (census log ENDSIBLING lines).

Disk watch: census-live DF_FREE_LIVE 8074383360 at probe
(census log). TMPIMAGE126 probe token 8082350080, TMPIMAGE125 probe token 8081694720, TMPIMAGE124 probe token 8093765632, TMPIMAGE123 probe token 8096612352, TMPIMAGE122 probe token 8106909696, TMPIMAGE121 probe token 8102637568, TMPIMAGE120 probe token 8110161920, ASSETS118 start token 8110493696, ASSETS118 end token 8109654016, TMPIMAGE119 probe token 8118411264, ASSETS117 start token 8114003968, ASSETS117 end token 8113778688, ASSETS120 start token 8099696640, ASSETS120 end token 8097738752, ASSETS121 start token 8090972160, ASSETS121 end token 8092643328, ASSETS122 start token 8083636224, ASSETS122 end token 8082812928 carried here in arithmetic.
Arithmetic: 8074383360-8082350080=-7966720
Arithmetic: 8074383360-8081694720=-7311360
Arithmetic: 8074383360-8093765632=-19382272
Arithmetic: 8074383360-8096612352=-22228992
Arithmetic: 8074383360-8106909696=-32526336
Arithmetic: 8074383360-8102637568=-28254208
Arithmetic: 8074383360-8110161920=-35778560
Arithmetic: 8074383360-8110493696=-36110336
Arithmetic: 8074383360-8109654016=-35270656
Arithmetic: 8074383360-8118411264=-44027904
Arithmetic: 8074383360-8114003968=-39620608
Arithmetic: 8074383360-8113778688=-39395328
Arithmetic: 8074383360-8099696640=-25313280
Arithmetic: 8074383360-8097738752=-23355392
8074383360-8090972160=-16588800
8074383360-8092643328=-18259968
8074383360-8083636224=-9252864
8074383360-8082812928=-8429568
Live free below TMPIMAGE126 probe by 7966720 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8074383360 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7655578
- NONZERO_TOTAL_BYTES_DU 1366802602
- ALL_PHASE_DU_TOTAL 1367125433
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8074383360

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-126 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts (this probe: phase-flash-pit.txt, phase-mcfgint-validate.txt, phase-push42-tree.txt). Own scratch `phase-tmpimage127` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status106/release104/hangsynth98/health133/assets123/devsess21/push197 + own — present as dir at snapshot: 5 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-shafix70, not briefed ACTIVE this lane; phase-status106/hangsynth98/assets123/devsess21/push197 briefed ACTIVE and present; phase-release104/health133 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE126

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE126:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE126 census snapshot: `phase-hangsynth97` 0, `phase-health133` 63497, `phase-push196` 5797, `phase-status105` 0.
New at census snapshot scan: `phase-assets123` 31075, `phase-devsess21` 2890, `phase-hangsynth98` 0, `phase-push197` 0, `phase-shafix70` 0, `phase-status106` 6473.
Changed: none among retained dirs at depth≤2/du.
Phase dirs excl. own 29 -> 31 (+2; +6 new -4 gone = +2; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7684434 -> 7655578 (-28856; gone nonzero -69294,
new nonzero +40438,
net -28856).
Arithmetic: 7655578-7684434=-28856
Arithmetic: 1366802602-1366831458=-28856
Arithmetic: 1367125433-1367154289=-28856
Arithmetic: 31-29=2
Arithmetic: 7-6=1
Arithmetic: 24-23=1
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 63497+5797=69294
Arithmetic: 31075+2890+6473=40438
Arithmetic: 0+0+0=0
Arithmetic: -69294+40438=-28856
Arithmetic: 40438-69294=-28856
Arithmetic: 117808+31075+2890+6473=158246
Arithmetic: 1366644356+158246=1366802602
Arithmetic: 7655578-7497332=158246
DU nonzero total 1366831458 -> 1366802602 (-28856). All-phase du
total 1367154289 -> 1367125433 (-28856). Zero count 23 -> 24
(depth≤2; new zero hangsynth98/push197/shafix70, gone zero hangsynth97/status105, gone nonzero health133/push196, new nonzero assets123/devsess21/status106).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:09:32. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets123 | 31075 | 31075 | 2 | 2026-12-12T06:09:26+02:00 | 2026-12-12T06:09:26+02:00 | ACTIVE (briefed) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-devsess21 | 2890 | 2890 | 2 | 2026-12-12T06:09:15+02:00 | 2026-12-12T06:09:15+02:00 | ACTIVE (briefed) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.789h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.285h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth98 | 0 | 0 | 0 | 2026-12-12T06:08:55+02:00 | 2026-12-12T06:08:55+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.446h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.289h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push197 | 0 | 0 | 0 | 2026-12-12T06:09:07+02:00 | 2026-12-12T06:09:07+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-shafix70 | 0 | 0 | 0 | 2026-12-12T06:09:30+02:00 | 2026-12-12T06:09:30+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status106 | 6473 | 6473 | 1 | 2026-12-12T06:08:53+02:00 | 2026-12-12T06:08:53+02:00 | ACTIVE (briefed) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release104, tmp/phase-health133 no dir at snapshot scan.
Endprobe churn: no dir new/gone 31 -> 31 excl. own (listdir only); sibling snapshots unchanged.
ASSETS123 sibling audit PRESENT 37155 at probe (logs 4 at probe / 4 at endprobe, scratch PRESENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
5 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7655578 B; nonzero `du -sb` total
1366802602 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367125433 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.068h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.446h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.211h old); touch newest 2026-12-11T19:50:13+02:00 (10.322h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:09:32+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE126/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 06:09:32 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE126 tokens
(untouched vs TMPIMAGE126); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.285 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.789 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.289 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:09:32+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.285h), before
2026-12-12T21:56:52+02:00 (drivers2, 15.789h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.289h). Live depth≤2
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
status106/release104/hangsynth98/health133/assets123/devsess21/push197/tmpimage127 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE126 hours 14.310/15.814/14.314 at
its probe, TMPIMAGE125 hours 14.331/15.836/14.335 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage127.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7655578,
NONZERO_TOTAL_BYTES_DU 1366802602, ALL_PHASE_DU_TOTAL 1367125433,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.285/15.789/14.289,
prior 14.310/15.814/14.314,
prior 14.331/15.836/14.335,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status106
tmp/phase-release104 tmp/phase-hangsynth98
tmp/phase-health133 tmp/phase-assets123
tmp/phase-devsess21 tmp/phase-push197
tmp/phase-tmpimage127 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-shafix70 tmp/stockxbl/xbl.elf,
delta arithmetic 7655578-7684434=-28856,
1366802602-1366831458=-28856, 1367125433-1367154289=-28856,
31-29=2, 7-6=1, 24-23=1,
8074383360, 8082350080, 8081694720, 8093765632, 8096612352, 8106909696, 8102637568, 8110161920, 8110493696, 8109654016, 8118411264, 8114003968, 8113778688, 8099696640, 8097738752, 8090972160, 8092643328, 8083636224, 8082812928,
31075, 2890, 6473, 40438, 69294, 63497, 5797, 158246, -28856, -7966720, -7311360, -19382272, -22228992, -32526336, -28254208, -35778560, -36110336, -35270656, -44027904, -39620608, -39395328, -25313280, -23355392, -16588800, -18259968, -9252864, -8429568, 10.446, 10.322, 8.211, 11.068,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage127-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage127/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage127-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage127-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage127-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage127-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage127.py`,
`logs/phase-tmpimage127-*.log`.
