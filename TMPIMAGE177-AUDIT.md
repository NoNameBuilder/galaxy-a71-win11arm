# TMPIMAGE177 audit — `tmp/phase-*` census #177 (REPORT ONLY)

Lane TMPIMAGE177. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage177/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage177-*.log`.
Harness: `scripts/test-tmpimage177.py`.

Sources read: `TMPIMAGE176-AUDIT.md` (30 dirs excl. own, 7 nonzero
7630336 B depth≤2 / 1366777360 B du, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 12.907h /
drivers2 14.411h / pack10 12.911h remaining then at
2026-12-12T07:32:10+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS169-AUDIT.md` sibling
snapshot-or-absent (PRESENT at probe and at endprobe
this lane, 21478 B, logs 9, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage177-census.log` (probe
2026-12-12T07:33:59+02:00, cutoff 2026-12-11T07:33:59+02:00;
end listdir re-check in same log 2026-12-12T07:34:01+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status138 audit PRESENT 44682 logs 5 scratch ABSENT;
release147 audit PRESENT 27843 logs 2 scratch ABSENT;
hangsynth127 audit ABSENT logs 1 scratch PRESENT;
shafix82 audit PRESENT 8113 logs 6 scratch ABSENT;
assets169 audit PRESENT 21478 logs 9 scratch ABSENT;
stocksess30 audit PRESENT 14774 logs 4 scratch ABSENT;
push230 audit ABSENT logs 0 scratch PRESENT;
tmpimage177 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status138 phase-release147 phase-hangsynth127 phase-shafix82 phase-assets169 phase-stocksess30 phase-push230 phase-tmpimage177.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
2 of 7 briefed slots excl. own (hangsynth127/push230 present; status138/release147/shafix82/assets169/stocksess30 no dir at snapshot).
Own `phase-tmpimage177` excluded from counts.
Churn TMPIMAGE176 probe (07:32:10) -> this probe scan (07:33:59):
`phase-assets169`, `phase-push229`, `phase-status138`, `phase-stocksess30` dirs gone vs TMPIMAGE176 census;
`phase-hangsynth127`, `phase-push230` dirs new at census snapshot vs TMPIMAGE176 census;
`phase-shafix82` dir present at this lane initial `tmp/` read (07:33:48 list), gone before census probe scan (briefed ACTIVE, no dir at snapshot; transient churn, snapshot only); `phase-stocksess30` also in that initial read, gone vs both TMPIMAGE176 and initial read by census;
guard trio + ipa + muperfect unchanged;
ASSETS169 audit PRESENT at probe (21478 B, logs 9, scratch ABSENT) and at endprobe (same; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:33:59 -> 07:34:01: dir list unchanged (28 -> 28 excl. own, listdir only, no new/gone);
sibling snapshots probe vs endprobe identical except push230 logs 0 -> 2 (census/first logs created during census; audit/scratch identical for all).

Disk watch: census-live DF_FREE_LIVE 7772409856 at probe
(census log). TMPIMAGE176 probe token 7776866304, TMPIMAGE175 probe token 7779987456, TMPIMAGE174 probe token 7786213376, TMPIMAGE173 probe token 7791624192, TMPIMAGE172 probe token 7800160256, TMPIMAGE171 probe token 7805325312, TMPIMAGE170 probe token 7810498560, TMPIMAGE169 probe token 7817240576, TMPIMAGE168 probe token 7826722816, TMPIMAGE167 probe token 7827406848, TMPIMAGE166 probe token 7837749248, TMPIMAGE165 probe token 7844392960, TMPIMAGE164 probe token 7852814336, TMPIMAGE163 probe token 7866617856, TMPIMAGE162 probe token 7867883520, ASSETS166 start token 7790510080, ASSETS166 end token 7790473216, ASSETS167 start token 7784042496, ASSETS167 end token 7783985152, ASSETS168 start token 7778562048, ASSETS168 end token 7778308096, ASSETS169 start token 7774556160, ASSETS169 end token 7778258944 carried here in arithmetic.
Arithmetic: 7772409856-7776866304=-4456448
Arithmetic: 7772409856-7779987456=-7577600
Arithmetic: 7772409856-7786213376=-13803520
Arithmetic: 7772409856-7791624192=-19214336
Arithmetic: 7772409856-7800160256=-27750400
Arithmetic: 7772409856-7805325312=-32915456
Arithmetic: 7772409856-7810498560=-38088704
Arithmetic: 7772409856-7817240576=-44830720
Arithmetic: 7772409856-7826722816=-54312960
Arithmetic: 7772409856-7827406848=-54996992
Arithmetic: 7772409856-7837749248=-65339392
Arithmetic: 7772409856-7844392960=-71983104
Arithmetic: 7772409856-7852814336=-80404480
Arithmetic: 7772409856-7866617856=-94208000
Arithmetic: 7772409856-7867883520=-95473664
Arithmetic: 7772409856-7790510080=-18100224
Arithmetic: 7772409856-7790473216=-18063360
Arithmetic: 7772409856-7784042496=-11632640
Arithmetic: 7772409856-7783985152=-11575296
Arithmetic: 7772409856-7778562048=-6152192
Arithmetic: 7772409856-7778308096=-5898240
Arithmetic: 7772409856-7774556160=-2146304
Arithmetic: 7772409856-7778258944=-5849088
Live free vs TMPIMAGE176 probe by -4456448 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7772409856 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7687313
- NONZERO_TOTAL_BYTES_DU 1366834337
- ALL_PHASE_DU_TOTAL 1367157168
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7772409856

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-176 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage177` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status138/release147/hangsynth127/shafix82/assets169/stocksess30/push230 + own — hangsynth127/push230 present, status138/release147/shafix82/assets169/stocksess30 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa; phase-hangsynth127 briefed ACTIVE zero present; phase-push230 briefed ACTIVE nonzero present, supersedes push229 gone vs TMPIMAGE176; phase-status138 briefed ACTIVE but no dir at snapshot (dir gone vs TMPIMAGE176, audit PRESENT 44682); phase-release147 briefed ACTIVE but no dir at snapshot; phase-shafix82 briefed ACTIVE but no dir at census snapshot (audit PRESENT 8113, scratch ABSENT; transient dir at lane start then gone); phase-assets169 briefed ACTIVE but no dir at snapshot (dir gone vs TMPIMAGE176); phase-stocksess30 briefed ACTIVE but no dir at snapshot (dir gone vs TMPIMAGE176)).

## Delta vs TMPIMAGE176

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE176:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE176 census scan: `phase-assets169`, `phase-push229`, `phase-status138`, `phase-stocksess30`.
New at census snapshot scan: `phase-hangsynth127`, `phase-push230`.
Changed continuing: none else (guard/ipa/muperfect unchanged; remaining continuing dirs zero unchanged); assets169 dir gone (briefed ACTIVE, no dir), push229 gone (superseded by push230), status138 dir gone (briefed ACTIVE, no dir), stocksess30 dir gone (briefed ACTIVE, no dir), hangsynth127 new zero ACTIVE, push230 new nonzero ACTIVE.
Phase dirs excl. own 30 -> 28 (-2; +2 new (hangsynth127/push230) -4 gone (assets169/push229/status138/stocksess30) = -2; scan snapshot 28, endprobe 28).
Depth≤2 nonzero total 7630336 -> 7687313 (+56977; gone nonzero -15196 (phase-assets169 2644 + phase-push229 7109 + phase-status138 5443),
new nonzero +72173 (phase-push230 72173),
changed continuing +0,
new zero +1 dir (phase-hangsynth127),
gone zero +1 dir (phase-stocksess30) counted in zero delta below,
guard/ipa/muperfect delta 0,
net +56977).
Arithmetic: 7687313-7630336=56977
Arithmetic: 1366834337-1366777360=56977
Arithmetic: 1367157168-1367100191=56977
Arithmetic: 28-30=-2
Arithmetic: 5-7=-2
Arithmetic: 23-23=0
Arithmetic: 7630336+56977=7687313
Arithmetic: 1366777360+56977=1366834337
Arithmetic: 1367100191+56977=1367157168
Arithmetic: 2644+7109+5443=15196
Arithmetic: -15196+72173=56977
Arithmetic: 1668659+11997+117808+5816676+72173=7687313
Arithmetic: 929689528+430722241+117808+6232587+72173=1366834337
Arithmetic: 1366834337+322831=1367157168
DU nonzero total 1366777360 -> 1366834337 (+56977). All-phase du
total 1367100191 -> 1367157168 (+56977). Zero count 23 -> 23
(depth≤2; gone zero stocksess30, gone nonzero assets169/push229/status138, new nonzero push230, new zero hangsynth127).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS169 audit PRESENT at probe and endprobe, scratch ABSENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:33:59. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.298h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.366h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.667h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.915h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.603h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.381h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.877h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.573h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.573h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.572h) |
| tmp/phase-hangsynth127 | 0 | 0 | 0 | 2026-12-12T07:33:20+02:00 | 2026-12-12T07:33:20+02:00 | ZERO ACTIVE briefed (<24h, 0.011h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.572h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.853h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.566h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.567h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.565h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.881h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.219h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.117h) |
| tmp/phase-push230 | 72173 | 72173 | 4 | 2026-12-12T07:33:13+02:00 | 2026-12-12T07:33:37+02:00 | ACTIVE briefed (<24h, 0.006h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.518h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.517h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.517h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.517h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.729h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.117h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.217h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.527h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status138 tmp/phase-release147 tmp/phase-shafix82 tmp/phase-assets169 tmp/phase-stocksess30 no dir at snapshot scan.
Endprobe churn: +0 28 -> 28 excl. own (listdir only, no new/gone); sibling snapshots identical probe vs endprobe except push230 logs 0 -> 2.
ASSETS169 sibling audit PRESENT at probe and at endprobe (21478 B, logs 9, scratch ABSENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
2 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7687313 B; nonzero `du -sb` total
1366834337 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367157168 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.476h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.853h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.619h old); touch newest 2026-12-11T19:50:13+02:00 (11.729h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:33:59+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE176/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:33:59+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE176 tokens
(untouched vs TMPIMAGE176); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.877 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.381 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.881 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:33:59+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.877h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.381h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.881h remaining). Live depth≤2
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
status138/release147/hangsynth127/shafix82/assets169/stocksess30/push230/tmpimage177 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE176 hours 12.907/14.411/12.911 at
its probe, TMPIMAGE175 hours 12.931/14.435/12.934, TMPIMAGE174 hours 12.956/14.460/12.960, TMPIMAGE173 hours 12.984/14.488/12.987, TMPIMAGE172 hours 13.021/14.525/13.025 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage177.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7687313,
NONZERO_TOTAL_BYTES_DU 1366834337, ALL_PHASE_DU_TOTAL 1367157168,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.877/14.381/12.881,
prior 12.907/14.411/12.911,
prior 12.931/14.435/12.934,
prior 12.956/14.460/12.960,
prior 12.984/14.488/12.987,
prior 13.021/14.525/13.025,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status138
tmp/phase-release147 tmp/phase-hangsynth127
tmp/phase-shafix82 tmp/phase-assets169
tmp/phase-stocksess30 tmp/phase-push230
tmp/phase-tmpimage177
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7687313-7630336=56977,
1366834337-1366777360=56977, 1367157168-1367100191=56977,
28-30=-2, 5-7=-2, 23-23=0,
7772409856, 7776866304, 7779987456, 7786213376, 7791624192, 7800160256,
56977, -4456448,
12.476, 11.853, 11.729, 9.619,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage177-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage177/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage177-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage177-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage177-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage177-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage177.py`,
`logs/phase-tmpimage177-*.log`.
