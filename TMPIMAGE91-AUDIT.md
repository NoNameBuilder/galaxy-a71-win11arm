# TMPIMAGE91 audit — `tmp/phase-*` census #91 (REPORT ONLY)

Lane TMPIMAGE91. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage91/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage91-*.log`. Harness:
`scripts/test-tmpimage91.py`.

Sources read: `TMPIMAGE90-AUDIT.md` (27 dirs excl. own, 4 nonzero
7615140 B depth≤2 / 1366762164 B du at its snapshot, 23 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.374h /
drivers2 16.878h / pack10 15.378h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS93-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 18821 B,
logs 2, scratch PRESENT).
Primary evidence: `logs/phase-tmpimage91-census.log` (probe
2026-12-12T05:05:58+02:00, cutoff 2026-12-11T05:05:58+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status82 audit ABSENT logs 1 scratch PRESENT;
release75 audit PRESENT 28144 logs 5 scratch ABSENT;
hangsynth73 audit ABSENT logs 6 scratch ABSENT;
health104 audit ABSENT logs 15 scratch PRESENT;
assets93 audit PRESENT 18821 logs 2 scratch PRESENT;
stocksess13 audit PRESENT 11673 logs 5 scratch ABSENT;
push175 audit ABSENT logs 0 scratch PRESENT;
shafix64 audit PRESENT 6896 logs 6 scratch ABSENT;
tmpimage91 audit ABSENT logs 1 scratch PRESENT;
tmpimage90 audit PRESENT 18328 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status82 phase-release75
phase-hangsynth73 phase-health104 phase-assets93
phase-stocksess13 phase-push175 phase-shafix64 phase-tmpimage91.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
4 of 8 briefed excl. own (status82 0 ACTIVE briefed;
health104 1931 ACTIVE briefed;
assets93 4467 ACTIVE briefed;
push175 0 ACTIVE briefed;
release75 no dir at snapshot; hangsynth73 no dir at snapshot;
stocksess13 no dir at snapshot; shafix64 no dir at snapshot;
audits present for release75/assets93/stocksess13/shafix64, absent for
status82/hangsynth73/health104/push175/tmpimage91, as above).
Own `phase-tmpimage91` excluded from counts.
Churn TMPIMAGE90 probe (05:04:11) -> this probe (05:05:58):
`phase-status81` 0 B dir gone;
`phase-hangsynth73` 0 B dir gone;
new `phase-assets93` 4467 B (ACTIVE briefed);
new `phase-health104` 1931 B (ACTIVE briefed);
new `phase-pitgate12` 0 B (ACTIVE-UNKNOWN);
new `phase-push175` 0 B (ACTIVE briefed);
new `phase-status82` 0 B (ACTIVE briefed).
Churn volatile during census minutes — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8279711744 at probe
(census log). TMPIMAGE90 probe token 8288002048, TMPIMAGE89 probe token 8288337920, TMPIMAGE88 probe token 8294342656, TMPIMAGE87 probe token 8302305280, TMPIMAGE86 probe token 8309407744, TMPIMAGE85 probe token 8316211200, TMPIMAGE84 probe token 8326676480, TMPIMAGE83 probe token 8327221248, TMPIMAGE82 probe token 8334594048, ASSETS90 start token 8302419968, ASSETS90 end token 8302047232, ASSETS91 start token 8293601280, ASSETS91 end token 8260710400, ASSETS93 start token 8284782592, ASSETS93 end token 8287694848 carried here in arithmetic (older tokens in TMPIMAGE90).
Arithmetic: 8279711744-8288002048=-8290304
Arithmetic: 8279711744-8288337920=-8626176
Arithmetic: 8279711744-8294342656=-14630912
Arithmetic: 8279711744-8302305280=-22593536
Arithmetic: 8279711744-8309407744=-29696000
Arithmetic: 8279711744-8316211200=-36499456
Arithmetic: 8279711744-8326676480=-46964736
Arithmetic: 8279711744-8327221248=-47509504
Arithmetic: 8279711744-8334594048=-54882304
Arithmetic: 8279711744-8302419968=-22708224
Arithmetic: 8279711744-8302047232=-22335488
Arithmetic: 8279711744-8293601280=-13889536
Arithmetic: 8279711744-8260710400=19001344
Arithmetic: 8279711744-8284782592=-5070848
Arithmetic: 8279711744-8287694848=-7983104
Live free below TMPIMAGE90 probe by 8290304 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8279711744 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7621538
- NONZERO_TOTAL_BYTES_DU 1366768562
- ALL_PHASE_DU_TOTAL 1367091393
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-90 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2 and briefed `phase-status82`/`phase-push175` 0). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage91` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status82/release75/hangsynth73/health104/assets93/stocksess13/push175/shafix64 + own — present as dir at snapshot: status82 0, health104 1931, assets93 4467, push175 0);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-pitgate12,
not briefed ACTIVE this lane; status81/hangsynth73
gone vs TMPIMAGE90, assets93/health104/pitgate12/push175/status82 new).

## Delta vs TMPIMAGE90

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE90:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE90 snapshot: `tmp/phase-status81` 0,
`tmp/phase-hangsynth73` 0.
New at census snapshot: `phase-assets93` 4467 (ACTIVE briefed),
`phase-health104` 1931 (ACTIVE briefed),
`phase-pitgate12` 0 (ACTIVE-UNKNOWN),
`phase-push175` 0 (ACTIVE briefed), `phase-status82` 0 (ACTIVE briefed).
Phase dirs excl. own 27 -> 30 (+3; -2 gone +5 new = +3).
Depth≤2 nonzero total 7615140 -> 7621538 (+6398; new assets93 +4467,
new health104 +1931, gone status81 +0, gone hangsynth73 +0,
net +6398).
Arithmetic: 4467+1931=6398
Arithmetic: 7621538-7615140=6398
Arithmetic: 1366768562-1366762164=6398
Arithmetic: 1367091393-1367084995=6398
Arithmetic: 30-27=3
Arithmetic: 6-4=2
Arithmetic: 24-23=1
Arithmetic: 11997+1668659+117808+5816676+4467+1931=7621538
Arithmetic: 430722241+929689528+117808+6232587+4467+1931=1366768562
Arithmetic: 1366768562+322831=1367091393
DU nonzero total 1366762164 -> 1366768562 (+6398). All-phase du
total 1367084995 -> 1367091393 (+6398). Zero count 23 -> 24
(depth≤2; gone zero status81/hangsynth73,
new zero pitgate12/push175/status82, new nonzero assets93/health104).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:05:58. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets93 | 4467 | 4467 | 1 | 2026-12-12T05:05:55+02:00 | 2026-12-12T05:05:55+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.848h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.344h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health104 | 1931 | 1931 | 1 | 2026-12-12T05:05:25+02:00 | 2026-12-12T05:05:25+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.387h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.348h remaining) |
| tmp/phase-pitgate12 | 0 | 0 | 0 | 2026-12-12T05:05:58+02:00 | 2026-12-12T05:05:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push175 | 0 | 0 | 0 | 2026-12-12T05:05:41+02:00 | 2026-12-12T05:05:41+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status82 | 0 | 0 | 0 | 2026-12-12T05:05:34+02:00 | 2026-12-12T05:05:34+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
status82/health104/assets93/push175 at snapshot).
Nonzero depth≤2 total 7621538 B; nonzero `du -sb` total
1366768562 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367091393 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.387h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.152h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:05:58+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE90/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:05:58 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE90 tokens
(untouched vs TMPIMAGE90); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.344 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.848 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.348 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:05:58+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.344h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.848h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.348h). Live depth≤2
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
status82/release75/hangsynth73/health104/assets93/stocksess13/push175/shafix64/tmpimage91 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE90 hours 15.374/16.878/15.378 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage91.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7621538,
NONZERO_TOTAL_BYTES_DU 1366768562, ALL_PHASE_DU_TOTAL 1367091393,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.344/16.848/15.348,
prior 15.374/16.878/15.378,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status82
tmp/phase-release75 tmp/phase-hangsynth73
tmp/phase-health104 tmp/phase-assets93
tmp/phase-stocksess13 tmp/phase-push175 tmp/phase-shafix64
tmp/phase-tmpimage91 tmp/phase-tmpimage90
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-status81 tmp/phase-hangsynth73
tmp/stockxbl/xbl.elf,
delta arithmetic 7621538-7615140=6398,
1366768562-1366762164=6398, 1367091393-1367084995=6398,
30-27=3, 6-4=2, 24-23=1,
4467+1931=6398,
8279711744, 8288002048, 8288337920, 8294342656, 8302305280, 8309407744, 8316211200, 8326676480, 8327221248, 8334594048, 8302419968, 8302047232, 8293601280, 8260710400, 8284782592, 8287694848,
18821, 28144, 11673, 18328, 6896, 4467, 1931, 6398, 9.387, 7.152,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage91-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage91/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage91-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage91-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage91-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage91-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage91.py`,
`logs/phase-tmpimage91-*.log`.
