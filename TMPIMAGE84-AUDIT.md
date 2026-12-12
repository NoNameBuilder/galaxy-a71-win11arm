# TMPIMAGE84 audit — `tmp/phase-*` census #84 (REPORT ONLY)

Lane TMPIMAGE84. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage84/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage84-*.log`. Harness:
`scripts/test-tmpimage84.py`.

Sources read: `TMPIMAGE83-AUDIT.md` (29 dirs excl. own, 7 nonzero
7636066 B depth≤2 / 1366783090 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.566h /
drivers2 17.070h / pack10 15.570h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS85-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, audit 19275,
logs 8, scratch ABSENT; carried DF tokens TMPIMAGE83 probe token 8327221248, TMPIMAGE82 probe token 8334594048, ASSETS85 start token 8333631488, TMPIMAGE81 probe token 8339529728, TMPIMAGE80 probe token 8348786688, TMPIMAGE79 probe token 8350412800, TMPIMAGE78 probe token 8367316992, ASSETS82 start token 8361074688, ASSETS82 end token 8359256064, TMPIMAGE77 probe token 8362643456, ASSETS81 start token 8364392448, ASSETS81 end token 8364212224),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage84-census.log` (probe
2026-12-12T04:54:18+02:00, cutoff 2026-12-11T04:54:18+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status77 audit PRESENT 46284 logs 2 scratch PRESENT;
assets85 audit PRESENT 19275 logs 8 scratch ABSENT;
health97 audit PRESENT 19460 logs 18 scratch ABSENT;
release70 audit PRESENT 31220 logs 1 scratch PRESENT;
phoneready12 audit PRESENT 9463 logs 6 scratch ABSENT;
hangsynth69 audit ABSENT logs 2 scratch PRESENT;
push170 audit PRESENT 4088 logs 3 scratch ABSENT;
tmpimage84 audit ABSENT logs 1 scratch PRESENT;
tmpimage83 audit PRESENT 19764 logs 6 scratch ABSENT;
Extra queried: health96 audit PRESENT 15468 logs 18 scratch ABSENT;
release69 audit PRESENT 30970 logs 5 scratch ABSENT.
ACTIVE_NAMES phase-status77 phase-assets85
phase-health97 phase-release70 phase-phoneready12
phase-hangsynth69 phase-push170 phase-tmpimage84.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
3 of 7 briefed excl. own (status77 7499 ACTIVE;
release70 4324 ACTIVE; hangsynth69 0 ZERO ACTIVE briefed;
assets85 no dir at snapshot; health97 no dir at snapshot;
phoneready12 no dir at snapshot; push170 no dir at snapshot;
audits present for status77/assets85/health97/release70/
phoneready12/push170/tmpimage83, absent for hangsynth69/tmpimage84, as above).
Own `phase-tmpimage84` excluded from counts.
Churn TMPIMAGE83 probe (04:52:40) -> this probe (04:54:18):
`phase-assets85` 2727 B dir gone;
`phase-push170` 10700 B dir gone;
`phase-release69` 0 B dir gone;
new `phase-assets86` 3346 B (ACTIVE-UNKNOWN, not briefed);
new `phase-release70` 4324 B (ACTIVE briefed);
new `phase-hangsynth69` 0 B (ACTIVE briefed, ZERO);
new `phase-shafix62` 0 B, new `phase-shafix63` 0 B (ACTIVE-UNKNOWN ZERO).
release70 audit size moved 30970 -> 31220 between pre-probe and
probe — churn volatile during census minutes — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8326676480 at probe
(census log). TMPIMAGE83 probe token 8327221248, TMPIMAGE82 probe token 8334594048, ASSETS85 start token 8333631488, TMPIMAGE81 probe token 8339529728, TMPIMAGE80 probe token 8348786688, TMPIMAGE79 probe token 8350412800, TMPIMAGE78 probe token 8367316992, ASSETS82 start token 8361074688, ASSETS82 end token 8359256064, TMPIMAGE77 probe token 8362643456, ASSETS81 start token 8364392448, ASSETS81 end token 8364212224 carried here in arithmetic (older tokens in TMPIMAGE83).
Arithmetic: 8326676480-8327221248=-544768
Arithmetic: 8326676480-8334594048=-7917568
Arithmetic: 8326676480-8333631488=-6955008
Arithmetic: 8326676480-8339529728=-12853248
Arithmetic: 8326676480-8348786688=-22110208
Arithmetic: 8326676480-8350412800=-23736320
Arithmetic: 8326676480-8367316992=-40640512
Arithmetic: 8326676480-8361074688=-34398208
Arithmetic: 8326676480-8359256064=-32579584
Arithmetic: 8326676480-8362643456=-35966976
Arithmetic: 8326676480-8364392448=-37715968
Arithmetic: 8326676480-8364212224=-37535744
Live free below TMPIMAGE83 probe by 544768 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8326676480 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7630309
- NONZERO_TOTAL_BYTES_DU 1366777333
- ALL_PHASE_DU_TOTAL 1367100164
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-83 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage84` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status77/assets85/
health97/release70/phoneready12/hangsynth69/push170 + own — present as dir at snapshot: status77 7499,
release70 4324, hangsynth69 0);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-assets86,
not briefed ACTIVE this lane; assets85/push170/release69
gone vs TMPIMAGE83, release70/hangsynth69 ACTIVE briefed new).

## Delta vs TMPIMAGE83

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE83:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE83 snapshot: `tmp/phase-assets85` 2727,
`tmp/phase-push170` 10700, `tmp/phase-release69` 0.
New at census snapshot: `phase-assets86` 3346 (ACTIVE-UNKNOWN),
`phase-release70` 4324 (ACTIVE briefed), `phase-hangsynth69` 0 (ACTIVE briefed ZERO),
`phase-shafix62` 0, `phase-shafix63` 0 (ACTIVE-UNKNOWN ZERO).
Phase dirs excl. own 29 -> 31 (+2; -3 gone +5 new = +2).
Depth≤2 nonzero total 7636066 -> 7630309 (-5757; gone assets85
-2727, gone push170 -10700, new assets86 +3346, new release70
+4324, net -5757).
Arithmetic: 2727+10700=13427
Arithmetic: 3346+4324=7670
Arithmetic: 7670-13427=-5757
Arithmetic: 7630309-7636066=-5757
Arithmetic: 1366777333-1366783090=-5757
Arithmetic: 1367100164-1367105921=-5757
Arithmetic: 31-29=2
Arithmetic: 7-7=0
Arithmetic: 24-22=2
Arithmetic: 3346+11997+1668659+117808+5816676+4324+7499=7630309
Arithmetic: 3346+430722241+929689528+117808+6232587+4324+7499=1366777333
Arithmetic: 1366777333+322831=1367100164
DU nonzero total 1366783090 -> 1366777333 (-5757). All-phase du
total 1367105921 -> 1367100164 (-5757). Zero count 22 -> 24
(depth≤2; gone zero release69, new zero hangsynth69/shafix62/shafix63,
gone nonzero assets85/push170, new nonzero assets86/release70).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:54:18. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets86 | 3346 | 3346 | 1 | 2026-12-12T04:54:15+02:00 | 2026-12-12T04:54:15+02:00 | ACTIVE-UNKNOWN (<24h, 0.001h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.043h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.539h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth69 | 0 | 0 | 0 | 2026-12-12T04:52:54+02:00 | 2026-12-12T04:52:54+02:00 | ZERO (ACTIVE briefed <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.192h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.543h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-release70 | 4324 | 4324 | 1 | 2026-12-12T04:54:01+02:00 | 2026-12-12T04:54:08+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-shafix62 | 0 | 0 | 0 | 2026-12-12T04:54:14+02:00 | 2026-12-12T04:54:14+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-shafix63 | 0 | 0 | 0 | 2026-12-12T04:54:14+02:00 | 2026-12-12T04:54:14+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status77 | 7499 | 7499 | 1 | 2026-12-12T04:52:21+02:00 | 2026-12-12T04:52:21+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
status77/release70/hangsynth69 at snapshot).
Nonzero depth≤2 total 7630309 B; nonzero `du -sb` total
1366777333 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367100164 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.192h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(6.957h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:54:18+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE83/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:54:18 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE83 tokens
(untouched vs TMPIMAGE83); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.539 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.043 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.543 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:54:18+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.539h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.043h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.543h). Live depth≤2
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
status77/assets85/health97/release70/phoneready12/hangsynth69/push170/tmpimage84 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE83 hours 15.566/17.070/15.570 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage84.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7630309,
NONZERO_TOTAL_BYTES_DU 1366777333, ALL_PHASE_DU_TOTAL 1367100164,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.539/17.043/15.543,
prior 15.566/17.070/15.570,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status77
tmp/phase-assets85 tmp/phase-health97
tmp/phase-release70 tmp/phase-phoneready12
tmp/phase-hangsynth69 tmp/phase-push170
tmp/phase-tmpimage84 tmp/phase-tmpimage83
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets86 tmp/phase-release69
tmp/phase-shafix62 tmp/phase-shafix63 tmp/stockxbl/xbl.elf,
delta arithmetic 7630309-7636066=-5757,
1366777333-1366783090=-5757, 1367100164-1367105921=-5757,
31-29=2, 7-7=0, 24-22=2,
2727+10700=13427, 3346+4324=7670, 7670-13427=-5757,
8326676480, 8327221248, 8334594048, 8333631488, 8339529728, 8348786688, 8350412800, 8367316992, 8361074688, 8359256064, 8362643456, 8364392448, 8364212224,
46284, 19275, 19460, 31220, 9463, 4088, 19764, 15468, 30970, 2727, 10700, 3346, 4324, 7499, 13427, 7670, 5757, 9.192,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage84-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage84/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage84-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage84-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage84-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage84-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage84.py`,
`logs/phase-tmpimage84-*.log`.
