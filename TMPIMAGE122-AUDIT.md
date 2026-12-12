# TMPIMAGE122 audit — `tmp/phase-*` census #122 (REPORT ONLY)

Lane TMPIMAGE122. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage122/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage122-*.log`.
Harness: `scripts/test-tmpimage122.py`.

Sources read: `TMPIMAGE121-AUDIT.md` (31 dirs excl. own, 8 nonzero
7678405 B depth≤2 / 1366825429 B du at its snapshot, 23 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.444h /
drivers2 15.949h / pack10 14.448h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS119-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe this lane,
logs 3 at probe, scratch PRESENT at probe scan; see below).
Primary evidence: `logs/phase-tmpimage122-census.log` (probe
2026-12-12T06:01:11+02:00, cutoff 2026-12-11T06:01:11+02:00;
end listdir re-check in same log 2026-12-12T06:01:12+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status103 audit PRESENT 47490 logs 5 scratch ABSENT;
release101 audit PRESENT 28227 logs 0 scratch ABSENT;
hangsynth94 audit ABSENT logs 6 scratch ABSENT;
health131 audit ABSENT logs 14 scratch PRESENT;
assets119 audit ABSENT logs 3 scratch PRESENT;
photorec18 audit ABSENT logs 1 scratch PRESENT;
push194 audit ABSENT logs 0 scratch PRESENT;
tmpimage122 audit ABSENT logs 1 scratch PRESENT (own).
ACTIVE_NAMES phase-status103 phase-release101 phase-hangsynth94 phase-health131 phase-assets119 phase-photorec18 phase-push194 phase-tmpimage122.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed excl. own (status103 no dir at snapshot;
release101 no dir at snapshot;
hangsynth94 no dir at snapshot;
health131 present 1387 B;
assets119 present 2658 B;
photorec18 present 0 B;
push194 present 370 B).
Own `phase-tmpimage122` excluded from counts.
Churn TMPIMAGE121 probe (05:59:57) -> this probe scan (06:01:11):
`phase-assets119` 2658 B, `phase-health131` 1387 B,
`phase-photorec18` 0 B, `phase-push194` 370 B dirs new vs TMPIMAGE121 census;
`phase-assets118` 42003 B, `phase-devsess20` 5378 B, `phase-hangsynth94` 0 B, `phase-health130` 0 B, `phase-push193` 10280 B, `phase-status103` 5604 B gone vs TMPIMAGE121 census;
guard trio + ipa + muperfect unchanged;
ASSETS119 audit ABSENT at probe (logs 3 at probe, scratch PRESENT at scan; sibling snapshot-or-absent, may churn after).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:01:11 -> 06:01:12: no dir new/gone (29 -> 29 excl. own, listdir only);
sibling snapshots unchanged at endprobe (census log ENDSIBLING lines).

Disk watch: census-live DF_FREE_LIVE 8106909696 at probe
(census log). TMPIMAGE121 probe token 8102637568, TMPIMAGE120 probe token 8110161920, ASSETS118 start token 8110493696, ASSETS118 end token 8109654016, TMPIMAGE119 probe token 8118411264, ASSETS117 start token 8114003968, ASSETS117 end token 8113778688 carried here in arithmetic.
Arithmetic: 8106909696-8102637568=4272128
Arithmetic: 8106909696-8110161920=-3252224
Arithmetic: 8106909696-8110493696=-3584000
Arithmetic: 8106909696-8109654016=-2744320
8106909696-8118411264=-11501568
8106909696-8114003968=-7094272
8106909696-8113778688=-6868992
Live free above TMPIMAGE121 probe by 4272128 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8106909696 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7619555
- NONZERO_TOTAL_BYTES_DU 1366766579
- ALL_PHASE_DU_TOTAL 1367089410
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8106909696

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-121 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts (this probe: phase-flash-pit.txt, phase-mcfgint-validate.txt, phase-push42-tree.txt). Own scratch `phase-tmpimage122` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status103/release101/hangsynth94/health131/assets119/photorec18/push194 + own — present as dir at snapshot: 4 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-health131/assets119/photorec18/push194 briefed ACTIVE and present; phase-status103/release101/hangsynth94 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE121

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE121:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE121 census snapshot: `phase-assets118` 42003, `phase-devsess20` 5378, `phase-hangsynth94` 0, `phase-health130` 0, `phase-push193` 10280, `phase-status103` 5604.
New at census snapshot scan: `phase-assets119` 2658, `phase-health131` 1387, `phase-photorec18` 0, `phase-push194` 370.
Changed: none among retained dirs (guard trio + ipa + muperfect unchanged; retained zero dirs mtimes unchanged).
Phase dirs excl. own 31 -> 29 (-2; +4 new -6 gone = -2; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7678405 -> 7619555 (-58850; gone nonzero -63265,
new nonzero +4415,
net -58850).
Arithmetic: 7619555-7678405=-58850
Arithmetic: 1366766579-1366825429=-58850
Arithmetic: 1367089410-1367148260=-58850
Arithmetic: 29-31=-2
Arithmetic: 7-8=-1
Arithmetic: 22-23=-1
Arithmetic: 11997+1668659+117808+5816676+2658+1387+370=7619555
Arithmetic: 430722241+929689528+117808+6232587+2658+1387+370=1366766579
Arithmetic: 1366766579+322831=1367089410
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 2658+1387+370=4415
Arithmetic: 42003+5378+10280+5604=63265
Arithmetic: 4415-63265=-58850
DU nonzero total 1366825429 -> 1366766579 (-58850). All-phase du
total 1367148260 -> 1367089410 (-58850). Zero count 23 -> 22
(depth≤2; new zero photorec18, gone zero hangsynth94/health130, gone nonzero status103/assets118/devsess20/push193; new nonzero assets119/health131/push194).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:01:11. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets119 | 2658 | 2658 | 1 | 2026-12-12T06:00:36+02:00 | 2026-12-12T06:00:36+02:00 | ACTIVE (briefed) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.928h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.424h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health131 | 1387 | 1387 | 2 | 2026-12-12T06:01:06+02:00 | 2026-12-12T06:01:07+02:00 | ACTIVE (briefed) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.307h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.428h remaining) |
| tmp/phase-photorec18 | 0 | 0 | 0 | 2026-12-12T06:00:56+02:00 | 2026-12-12T06:00:56+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push194 | 370 | 370 | 1 | 2026-12-12T06:00:46+02:00 | 2026-12-12T06:00:46+02:00 | ACTIVE (briefed) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status103, tmp/phase-release101, tmp/phase-hangsynth94 no dir at snapshot scan.
Endprobe churn: no dir new/gone 29 -> 29 excl. own (listdir only); sibling snapshots unchanged.
ASSETS119 sibling audit ABSENT at probe (logs 3 at probe / 3 at endprobe, scratch PRESENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
4 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7619555 B; nonzero `du -sb` total
1366766579 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367089410 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (10.929h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.307h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.072h old); touch newest 2026-12-11T19:50:13+02:00 (10.183h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:01:11+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE121/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 06:01:11 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE121 tokens
(untouched vs TMPIMAGE121); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.424 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.928 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.428 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:01:11+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.424h), before
2026-12-12T21:56:52+02:00 (drivers2, 15.928h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.428h). Live depth≤2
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
status103/release101/hangsynth94/health131/assets119/photorec18/push194/tmpimage122 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE121 hours 14.444/15.949/14.448 at
its probe, TMPIMAGE120 hours 14.475/15.979/14.479 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage122.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7619555,
NONZERO_TOTAL_BYTES_DU 1366766579, ALL_PHASE_DU_TOTAL 1367089410,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.424/15.928/14.428,
prior 14.444/15.949/14.448,
prior 14.475/15.979/14.479,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status103
tmp/phase-release101 tmp/phase-hangsynth94
tmp/phase-health131 tmp/phase-assets119
tmp/phase-photorec18 tmp/phase-push194
tmp/phase-tmpimage122 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/stockxbl/xbl.elf,
delta arithmetic 7619555-7678405=-58850,
1366766579-1366825429=-58850, 1367089410-1367148260=-58850,
29-31=-2, 7-8=-1, 22-23=-1,
8106909696, 8102637568, 8110161920, 8110493696, 8109654016, 8118411264, 8114003968, 8113778688,
47490, 28227, 2658, 1387, 370, 4415, 63265, 4272128, -3252224, -3584000, -2744320, -11501568, -7094272, -6868992, 10.307, 10.183, 8.072, 10.929,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage122-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage122/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage122-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage122-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage122-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage122-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage122.py`,
`logs/phase-tmpimage122-*.log`.
