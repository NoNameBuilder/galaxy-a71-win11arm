# TMPIMAGE59 audit — `tmp/phase-*` census #59 (REPORT ONLY)

Lane TMPIMAGE59. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage59/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage59-*.log`. Harness:
`scripts/test-tmpimage59.py`.

Sources read: `TMPIMAGE58-AUDIT.md` (28 dirs excl. own, 6 nonzero
7622225 B depth≤2 / 1366769249 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 16.321h /
drivers2 17.825h / pack10 16.325h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS66-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below,
logs 3, scratch PRESENT; carried DF_FREE tokens from
TMPIMAGE58 probe 8473686016, TMPIMAGE57 probe 8487600128,
TMPIMAGE56 probe 8495206400, TMPIMAGE55 probe 8500531200,
TMPIMAGE54 probe 8503881728, TMPIMAGE53 probe 8511963136,
TMPIMAGE52 probe 8513777664, TMPIMAGE51 probe 8518135808,
TMPIMAGE50 probe 8523534336, TMPIMAGE49 probe 8529780736),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage59-census.log` (probe
2026-12-12T04:08:57+02:00, log exact 2026-12-12T04:08:57.865491+02:00,
cutoff 2026-12-11T04:08:57+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
hangsynth52 audit ABSENT logs 1 scratch PRESENT;
release52 audit PRESENT 30840 logs 3 scratch PRESENT;
outcomerc3 audit PRESENT 5953 logs 5 scratch ABSENT;
health80 audit ABSENT logs 15 scratch PRESENT;
assets66 audit ABSENT logs 3 scratch PRESENT;
status61 audit ABSENT logs 1 scratch PRESENT;
push150 audit PRESENT 4005 logs 4 scratch ABSENT;
tmpimage59 audit ABSENT logs 1 scratch PRESENT;
tmpimage58 audit PRESENT 18601 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-hangsynth52 phase-release52
phase-outcomerc3 phase-health80 phase-assets66
phase-status61 phase-push150 phase-tmpimage59.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
4 of 7 briefed excl. own (assets66 2435 ACTIVE,
hangsynth52 24169 ACTIVE, health80 zero ACTIVE,
status61 zero ACTIVE; release52/outcomerc3/push150
no dir at snapshot;
audits present for release52/outcomerc3/push150,
absent for hangsynth52/health80/assets66/status61/tmpimage59,
as above).
Own `phase-tmpimage59` excluded from counts.
Pre-probe `ls` at 2026-12-12T04:08:50+02:00 still showed
`tmp/phase-release52/` and `tmp/phase-push150/`; sibling scan
had release52 scratch PRESENT, row enumeration absent for
release52/push150 — volatile churn within census.
Churn TMPIMAGE58 probe (04:07:21) -> this probe (04:08:57):
`phase-assets65` 2421 B dir gone,
`phase-devsess8` 0 B dir gone,
`phase-status60` 4664 B dir gone;
new `phase-assets66` 2435 B (ACTIVE briefed),
`phase-hangsynth52` 24169 B (ACTIVE briefed),
`phase-health80` 0 B (ACTIVE briefed),
`phase-status61` 0 B (ACTIVE briefed).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8466755584 at probe
(census log). TMPIMAGE58 probe token 8473686016, TMPIMAGE57
probe token 8487600128, TMPIMAGE56 probe token 8495206400,
TMPIMAGE55 probe token 8500531200, TMPIMAGE54 probe token
8503881728, TMPIMAGE53 probe token 8511963136, TMPIMAGE52
probe token 8513777664, TMPIMAGE51 probe token 8518135808,
TMPIMAGE50 probe token 8523534336, TMPIMAGE49 probe token
8529780736 carried here in arithmetic.
Arithmetic: 8466755584-8473686016=-6930432
Arithmetic: 8466755584-8487600128=-20844544
Arithmetic: 8466755584-8495206400=-28450816
Arithmetic: 8466755584-8500531200=-33775616
Arithmetic: 8466755584-8503881728=-37126144
Arithmetic: 8466755584-8511963136=-45207552
Arithmetic: 8466755584-8513777664=-47022080
Arithmetic: 8466755584-8518135808=-51380224
Arithmetic: 8466755584-8523534336=-56778752
Arithmetic: 8466755584-8529780736=-63025152
Live free below TMPIMAGE58 probe by 6930432 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8466755584 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7641744
- NONZERO_TOTAL_BYTES_DU 1366788768
- ALL_PHASE_DU_TOTAL 1367111599
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-58 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage59` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (hangsynth52/release52/outcomerc3/
health80/assets66/status61/push150 + own — present as dir
at snapshot: assets66 2435 ACTIVE, hangsynth52 24169 ACTIVE,
health80 zero ACTIVE, status61 zero ACTIVE);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — now < crossing =
HOLD-not-stale (below), now past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane).

## Delta vs TMPIMAGE58

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE58:
drivers2 newest 2026-12-11T21:56:52+02:00 (`.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE58 snapshot: `tmp/phase-assets65` 2421,
`tmp/phase-devsess8` 0, `tmp/phase-status60` 4664.
New at census snapshot: `phase-assets66` 2435 (ACTIVE briefed),
`phase-hangsynth52` 24169 (ACTIVE briefed),
`phase-health80` 0 (ACTIVE briefed),
`phase-status61` 0 (ACTIVE briefed);
Phase dirs excl. own 28 -> 29 (+1 net: +4 new -3 gone).
Depth≤2 nonzero total 7622225 -> 7641744 (+19519; new assets66
+2435 + hangsynth52 +24169 + health80 +0 + status61 +0,
gone assets65 -2421 + devsess8 -0 + status60 -4664,
net +19519).
Arithmetic: 7641744-7622225=19519
Arithmetic: 1366788768-1366769249=19519
Arithmetic: 1367111599-1367092080=19519
Arithmetic: 29-28=1
Arithmetic: 6-6=0
Arithmetic: 23-22=1
Arithmetic: 2435+24169-2421-4664=19519
Arithmetic: 2435+11997+24169+1668659+117808+5816676=7641744
Arithmetic: 2435+430722241+24169+929689528+117808+6232587=1366788768
Arithmetic: 1366788768+322831=1367111599
DU nonzero total 1366769249 -> 1366788768 (+19519). All-phase du
total 1367092080 -> 1367111599 (+19519). Zero count 22 -> 23
(depth≤2; devsess8 zero gone, health80+status61 zero new, assets65+status60 nonzero gone, assets66+hangsynth52 nonzero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:08:57. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets66 | 2435 | 2435 | 1 | 2026-12-12T04:08:06+02:00 | 2026-12-12T04:08:06+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.799h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.294h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth52 | 24169 | 24169 | 1 | 2026-12-12T04:08:11+02:00 | 2026-12-12T04:08:49+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-health80 | 0 | 0 | 0 | 2026-12-12T04:08:03+02:00 | 2026-12-12T04:08:03+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 8.436h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.298h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status61 | 0 | 0 | 0 | 2026-12-12T04:08:54+02:00 | 2026-12-12T04:08:54+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
assets66/hangsynth52/health80/status61 at snapshot).
Nonzero depth≤2 total 7641744 B; nonzero `du -sb` total
1366788768 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367111599 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (8.436h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(6.202h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:08:57+02:00. All `du -sb` rc0, no
timeout/partial (DU_PARTIALS []).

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

Carried from TMPIMAGE58/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:08:57 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE58 tokens
(untouched vs TMPIMAGE58); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 16.294 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.799 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.298 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:08:57+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.294h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.799h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.298h). Live depth≤2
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
hangsynth52/release52/outcomerc3/health80/assets66/status61/
push150/tmpimage59 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE58 hours 16.321/17.825/16.325 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage59.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7641744,
NONZERO_TOTAL_BYTES_DU 1366788768, ALL_PHASE_DU_TOTAL 1367111599,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.294/17.799/16.298,
prior 16.321/17.825/16.325,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-hangsynth52
tmp/phase-release52 tmp/phase-outcomerc3
tmp/phase-health80 tmp/phase-assets66
tmp/phase-status61 tmp/phase-push150 tmp/phase-tmpimage59
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-assets65
tmp/phase-devsess8 tmp/phase-status60
tmp/phase-tmpimage58 tmp/stockxbl/xbl.elf,
delta arithmetic 7641744-7622225=19519,
1366788768-1366769249=19519, 1367111599-1367092080=19519,
29-28=1, 6-6=0, 23-22=1, 8466755584, 8473686016, 8487600128, 8495206400, 8500531200, 8503881728, 8511963136, 8513777664, 8518135808, 8523534336, 8529780736,
30840, 5953, 4005, 18601, 2421, 2435, 24169, 4664,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage59-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage59/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage59-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage59-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage59-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage59-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage59.py`,
`logs/phase-tmpimage59-*.log`.
