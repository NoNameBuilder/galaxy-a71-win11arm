# TMPIMAGE121 audit — `tmp/phase-*` census #121 (REPORT ONLY)

Lane TMPIMAGE121. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage121/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage121-*.log`.
Harness: `scripts/test-tmpimage121.py`.

Sources read: `TMPIMAGE120-AUDIT.md` (29 dirs excl. own, 5 nonzero
7663192 B depth≤2 / 1366810216 B du at its snapshot, 24 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.475h /
drivers2 15.979h / pack10 14.479h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS118-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe this lane,
30870 B, logs 4 at probe / 5 at endprobe, scratch PRESENT at
probe scan; see below).
Primary evidence: `logs/phase-tmpimage121-census.log` (probe
2026-12-12T05:59:57+02:00, cutoff 2026-12-11T05:59:57+02:00;
end listdir re-check in same log 2026-12-12T05:59:58+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status103 audit ABSENT logs 1 scratch PRESENT;
release100 audit PRESENT 28594 logs 5 scratch ABSENT;
hangsynth94 audit ABSENT logs 1 scratch PRESENT;
health130 audit ABSENT logs 15 scratch PRESENT;
assets118 audit PRESENT 30870 logs 4 scratch PRESENT;
devsess20 audit ABSENT logs 1 scratch PRESENT;
push193 audit ABSENT logs 0 scratch PRESENT;
tmpimage121 audit ABSENT logs 1 scratch PRESENT (own).
ACTIVE_NAMES phase-status103 phase-release100 phase-hangsynth94 phase-health130 phase-assets118 phase-devsess20 phase-push193 phase-tmpimage121.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
6 of 7 briefed excl. own (status103 present 5604 B;
release100 no dir at snapshot;
hangsynth94 present 0 B;
health130 present 0 B;
assets118 present 42003 B;
devsess20 present 5378 B;
push193 present 10280 B).
Own `phase-tmpimage121` excluded from counts.
Churn TMPIMAGE120 probe (05:58:08) -> this probe scan (05:59:57):
`phase-assets118` 42003 B, `phase-devsess20` 5378 B,
`phase-hangsynth94` 0 B, `phase-health130` 0 B,
`phase-status103` 5604 B dirs new vs TMPIMAGE120 census;
`phase-hangsynth93` 48052 B, `phase-pitgate18` 0 B, `phase-status102` 0 B gone vs TMPIMAGE120 census;
`phase-push193` 0 B -> 10280 B changed vs TMPIMAGE120 census;
guard trio + ipa + muperfect unchanged;
ASSETS118 audit PRESENT at probe (30870 B, logs 4 at probe, scratch PRESENT at scan; sibling snapshot-or-absent, may churn after).
Churn volatile during census minutes — snapshot only.
Endprobe churn 05:59:57 -> 05:59:58: no dir new/gone (31 -> 31 excl. own, listdir only), `phase-assets118` dir mtime 05:59:52 -> 05:59:57;
sibling snapshots unchanged at endprobe except assets118 logs 4 -> 5 and push193 logs 0 -> 1 (census log ENDSIBLING lines).

Disk watch: census-live DF_FREE_LIVE 8102637568 at probe
(census log). TMPIMAGE120 probe token 8110161920, ASSETS118 start token 8110493696, ASSETS118 end token 8109654016, TMPIMAGE119 probe token 8118411264, ASSETS117 start token 8114003968, ASSETS117 end token 8113778688 carried here in arithmetic.
Arithmetic: 8102637568-8110161920=-7524352
Arithmetic: 8102637568-8110493696=-7856128
Arithmetic: 8102637568-8109654016=-7016448
Arithmetic: 8102637568-8118411264=-15773696
Arithmetic: 8102637568-8114003968=-11366400
Arithmetic: 8102637568-8113778688=-11141120
Live free below TMPIMAGE120 probe by 7524352 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8102637568 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 8
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7678405
- NONZERO_TOTAL_BYTES_DU 1366825429
- ALL_PHASE_DU_TOTAL 1367148260
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8102637568

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-120 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts (this probe: phase-flash-pit.txt, phase-mcfgint-validate.txt, phase-push42-tree.txt). Own scratch `phase-tmpimage121` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status103/release100/hangsynth94/health130/assets118/devsess20/push193 + own — present as dir at snapshot: 6 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-status103/hangsynth94/health130/assets118/devsess20/push193 briefed ACTIVE and present; phase-release100 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE120

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE120:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE120 census snapshot: `phase-hangsynth93` 48052, `phase-pitgate18` 0, `phase-status102` 0.
New at census snapshot scan: `phase-assets118` 42003, `phase-devsess20` 5378, `phase-hangsynth94` 0, `phase-health130` 0, `phase-status103` 5604.
Changed: `phase-push193` 0 -> 10280 (zero to nonzero).
Phase dirs excl. own 29 -> 31 (+2; +5 new -3 gone = +2; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7663192 -> 7678405 (+15213; gone nonzero -48052,
new nonzero +52985, push193 +10280,
net +15213).
Arithmetic: 7678405-7663192=15213
Arithmetic: 1366825429-1366810216=15213
Arithmetic: 1367148260-1367133047=15213
Arithmetic: 31-29=2
Arithmetic: 8-5=3
Arithmetic: 23-24=-1
Arithmetic: 11997+1668659+117808+5816676+42003+5378+10280+5604=7678405
Arithmetic: 430722241+929689528+117808+6232587+42003+5378+10280+5604=1366825429
Arithmetic: 1366825429+322831=1367148260
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 42003+5378+5604=52985
Arithmetic: 52985+10280-48052=15213
DU nonzero total 1366810216 -> 1366825429 (+15213). All-phase du
total 1367133047 -> 1367148260 (+15213). Zero count 24 -> 23
(depth≤2; new zero hangsynth94/health130, push193 zero->nonzero, gone zero pitgate18/status102; new nonzero assets118/devsess20/status103, gone nonzero hangsynth93).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:59:57. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets118 | 42003 | 42003 | 3 | 2026-12-12T05:59:52+02:00 | 2026-12-12T05:59:52+02:00 | ACTIVE (briefed) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-devsess20 | 5378 | 5378 | 1 | 2026-12-12T05:59:30+02:00 | 2026-12-12T05:59:30+02:00 | ACTIVE (briefed) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.949h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.444h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth94 | 0 | 0 | 0 | 2026-12-12T05:59:05+02:00 | 2026-12-12T05:59:05+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-health130 | 0 | 0 | 0 | 2026-12-12T05:59:12+02:00 | 2026-12-12T05:59:12+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.286h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.448h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push193 | 10280 | 10280 | 1 | 2026-12-12T05:59:00+02:00 | 2026-12-12T05:59:00+02:00 | ACTIVE (briefed) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status103 | 5604 | 5604 | 1 | 2026-12-12T05:59:14+02:00 | 2026-12-12T05:59:14+02:00 | ACTIVE (briefed) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release100 no dir at snapshot scan.
Endprobe churn: no dir new/gone 31 -> 31 excl. own (listdir only); sibling snapshots unchanged except assets118/push193 log counts.
ASSETS118 sibling audit PRESENT at probe (30870 B, logs 4 at probe / 5 at endprobe, scratch PRESENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
6 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7678405 B; nonzero `du -sb` total
1366825429 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367148260 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (10.909h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.286h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.051h old); touch newest 2026-12-11T19:50:13+02:00 (10.162h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:59:57+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE120/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:59:57 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE120 tokens
(untouched vs TMPIMAGE120); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.444 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.949 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.448 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:59:57+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.444h), before
2026-12-12T21:56:52+02:00 (drivers2, 15.949h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.448h). Live depth≤2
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
status103/release100/hangsynth94/health130/assets118/devsess20/push193/tmpimage121 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE120 hours 14.475/15.979/14.479 at
its probe, TMPIMAGE119 hours 14.507/16.011/14.511 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage121.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7678405,
NONZERO_TOTAL_BYTES_DU 1366825429, ALL_PHASE_DU_TOTAL 1367148260,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.444/15.949/14.448,
prior 14.475/15.979/14.479,
prior 14.507/16.011/14.511,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status103
tmp/phase-release100 tmp/phase-hangsynth94
tmp/phase-health130 tmp/phase-assets118
tmp/phase-devsess20 tmp/phase-push193
tmp/phase-tmpimage121 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/stockxbl/xbl.elf,
delta arithmetic 7678405-7663192=15213,
1366825429-1366810216=15213, 1367148260-1367133047=15213,
31-29=2, 8-5=3, 23-24=-1,
8102637568, 8110161920, 8110493696, 8109654016, 8118411264, 8114003968, 8113778688,
28594, 30870, 42003, 5378, 10280, 5604, 52985, -7524352, -7856128, -7016448, -15773696, -11366400, -11141120, 10.286, 10.162, 8.051, 10.909,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage121-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage121/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage121-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage121-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage121-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage121-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage121.py`,
`logs/phase-tmpimage121-*.log`.
