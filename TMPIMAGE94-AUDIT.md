# TMPIMAGE94 audit — `tmp/phase-*` census #94 (REPORT ONLY)

Lane TMPIMAGE94. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage94/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage94-*.log`. Harness:
`scripts/test-tmpimage94.py`.

Sources read: `TMPIMAGE93-AUDIT.md` (30 dirs excl. own, 7 nonzero
7674619 B depth≤2 / 1366821643 B du at its snapshot, 23 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.298h /
drivers2 16.802h / pack10 15.302h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS95-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below, logs 3,
scratch PRESENT; `ASSETS94-AUDIT.md` PRESENT 16253 B, logs 8,
scratch ABSENT at same probe).
Primary evidence: `logs/phase-tmpimage94-census.log` (probe
2026-12-12T05:10:21+02:00, cutoff 2026-12-11T05:10:21+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status84 audit ABSENT logs 0 scratch PRESENT;
release77 audit PRESENT 29714 logs 1 scratch ABSENT;
hangsynth75 audit ABSENT logs 0 scratch PRESENT;
health106 audit PRESENT 15455 logs 19 scratch ABSENT;
assets95 audit ABSENT logs 3 scratch PRESENT;
phoneready14 audit ABSENT logs 1 scratch ABSENT;
push177 audit ABSENT logs 0 scratch ABSENT;
tmpimage94 audit ABSENT logs 1 scratch PRESENT;
tmpimage93 audit PRESENT 19754 logs 6 scratch ABSENT;
assets94 audit PRESENT 16253 logs 8 scratch ABSENT.
ACTIVE_NAMES phase-status84 phase-release77
phase-hangsynth75 phase-health106 phase-assets95
phase-phoneready14 phase-push177 phase-tmpimage94.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
3 of 7 briefed excl. own (status84 5728 ACTIVE briefed;
hangsynth75 40828 ACTIVE briefed;
assets95 2915 ACTIVE briefed;
release77 no dir at snapshot (audit PRESENT 29714);
health106 no dir at snapshot (audit PRESENT 15455);
phoneready14 no dir at snapshot (audit ABSENT);
push177 no dir at snapshot (audit ABSENT)).
Own `phase-tmpimage94` excluded from counts.
Churn TMPIMAGE93 probe (05:08:43) -> this probe (05:10:21):
`phase-assets94` 0 B dir gone;
`phase-hangsynth74` 53071 B dir gone;
`phase-health105` 0 B dir gone;
`phase-push176` 41 B dir gone;
`phase-status83` 6367 B dir gone;
new `phase-assets95` 2915 B (ACTIVE briefed);
new `phase-hangsynth75` 40828 B (ACTIVE briefed);
new `phase-status84` 5728 B (ACTIVE briefed).
Churn volatile during census minutes — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8264593408 at probe
(census log). TMPIMAGE93 probe token 8272564224, TMPIMAGE92 probe token 8273416192, TMPIMAGE91 probe token 8279711744, TMPIMAGE90 probe token 8288002048, TMPIMAGE89 probe token 8288337920, TMPIMAGE88 probe token 8294342656, TMPIMAGE87 probe token 8302305280, TMPIMAGE86 probe token 8309407744, TMPIMAGE85 probe token 8316211200, TMPIMAGE84 probe token 8326676480, TMPIMAGE83 probe token 8327221248, TMPIMAGE82 probe token 8334594048, ASSETS90 start token 8302419968, ASSETS90 end token 8302047232, ASSETS91 start token 8293601280, ASSETS91 end token 8260710400, ASSETS93 start token 8273739776, ASSETS93 end token 8273690624 carried here in arithmetic.
Arithmetic: 8264593408-8272564224=-7970816
Arithmetic: 8264593408-8273416192=-8822784
Arithmetic: 8264593408-8279711744=-15118336
Arithmetic: 8264593408-8288002048=-23408640
Arithmetic: 8264593408-8288337920=-23744512
Arithmetic: 8264593408-8294342656=-29749248
Arithmetic: 8264593408-8302305280=-37711872
Arithmetic: 8264593408-8309407744=-44814336
Arithmetic: 8264593408-8316211200=-51617792
Arithmetic: 8264593408-8326676480=-62083072
Arithmetic: 8264593408-8327221248=-62627840
Arithmetic: 8264593408-8334594048=-70000640
Arithmetic: 8264593408-8302419968=-37826560
Arithmetic: 8264593408-8302047232=-37453824
Arithmetic: 8264593408-8293601280=-29007872
Arithmetic: 8264593408-8260710400=3883008
Arithmetic: 8264593408-8284782592=-20189184
Arithmetic: 8264593408-8287694848=-23101440
Arithmetic: 8264593408-8273739776=-9146368
Arithmetic: 8264593408-8273690624=-9097216
Live free below TMPIMAGE93 probe by 7970816 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8264593408 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 21
- NONZERO_TOTAL_BYTES_DEPTH2 7664611
- NONZERO_TOTAL_BYTES_DU 1366811635
- ALL_PHASE_DU_TOTAL 1367134466
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-93 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (21; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage94` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status84/release77/hangsynth75/health106/assets95/phoneready14/push177 + own — present as dir at snapshot: status84 5728, hangsynth75 40828, assets95 2915);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa,
not briefed ACTIVE this lane; assets94/hangsynth74/health105/push176/status83
gone vs TMPIMAGE93, assets95/hangsynth75/status84 new).

## Delta vs TMPIMAGE93

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE93:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE93 snapshot: `tmp/phase-assets94` 0,
`tmp/phase-hangsynth74` 53071, `tmp/phase-health105` 0,
`tmp/phase-push176` 41, `tmp/phase-status83` 6367.
New at census snapshot: `phase-assets95` 2915 (ACTIVE briefed),
`phase-hangsynth75` 40828 (ACTIVE briefed),
`phase-status84` 5728 (ACTIVE briefed).
Phase dirs excl. own 30 -> 28 (-2; -5 gone +3 new = -2).
Depth≤2 nonzero total 7674619 -> 7664611 (-10008; new assets95/hangsynth75/status84 +49471,
gone hangsynth74/push176/status83 -59479, gone assets94/health105 -0, net -10008).
Arithmetic: 40828+2915=43743
Arithmetic: 43743+5728=49471
Arithmetic: 53071+41=53112
Arithmetic: 53112+6367=59479
Arithmetic: 49471-59479=-10008
Arithmetic: 7664611-7674619=-10008
Arithmetic: 1366811635-1366821643=-10008
Arithmetic: 1367134466-1367144474=-10008
Arithmetic: 28-30=-2
Arithmetic: 7-7=0
Arithmetic: 21-23=-2
Arithmetic: 11997+1668659+117808+5816676+2915+40828+5728=7664611
Arithmetic: 430722241+929689528+117808+6232587+2915+40828+5728=1366811635
Arithmetic: 1366811635+322831=1367134466
DU nonzero total 1366821643 -> 1366811635 (-10008). All-phase du
total 1367144474 -> 1367134466 (-10008). Zero count 23 -> 21
(depth≤2; gone zero assets94/health105, gone nonzero hangsynth74/push176/status83,
new nonzero assets95/hangsynth75/status84).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:10:21. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets95 | 2915 | 2915 | 1 | 2026-12-12T05:10:02+02:00 | 2026-12-12T05:10:02+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.775h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.271h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth75 | 40828 | 40828 | 1 | 2026-12-12T05:10:04+02:00 | 2026-12-12T05:10:18+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.459h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.275h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status84 | 5728 | 5728 | 1 | 2026-12-12T05:10:18+02:00 | 2026-12-12T05:10:18+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 21 depth≤2; briefed-ACTIVE dirs present
status84/hangsynth75/assets95 at snapshot).
Nonzero depth≤2 total 7664611 B; nonzero `du -sb` total
1366811635 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367134466 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.459h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.225h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:10:21+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE93/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:10:21 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE93 tokens
(untouched vs TMPIMAGE93); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.271 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.775 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.275 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:10:21+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.271h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.775h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.275h). Live depth≤2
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
status84/release77/hangsynth75/health106/assets95/phoneready14/push177/tmpimage94 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE93 hours 15.298/16.802/15.302 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage94.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 21 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7664611,
NONZERO_TOTAL_BYTES_DU 1366811635, ALL_PHASE_DU_TOTAL 1367134466,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.271/16.775/15.275,
prior 15.298/16.802/15.302,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status84
tmp/phase-release77 tmp/phase-hangsynth75
tmp/phase-health106 tmp/phase-assets95
tmp/phase-phoneready14 tmp/phase-push177
tmp/phase-tmpimage94 tmp/phase-tmpimage93
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-hangsynth74 tmp/phase-assets94
tmp/phase-health105 tmp/phase-push176 tmp/phase-status83
tmp/stockxbl/xbl.elf,
delta arithmetic 7664611-7674619=-10008,
1366811635-1366821643=-10008, 1367134466-1367144474=-10008,
28-30=-2, 7-7=0, 21-23=-2,
40828+2915=43743, 43743+5728=49471, 49471-59479=-10008,
53071+41=53112, 53112+6367=59479,
8264593408, 8272564224, 8273416192, 8279711744, 8288002048, 8288337920, 8294342656, 8302305280, 8309407744, 8316211200, 8326676480, 8327221248, 8334594048, 8302419968, 8302047232, 8293601280, 8260710400, 8284782592, 8287694848, 8273739776, 8273690624,
29714, 15455, 16253, 19754, 2915, 40828, 5728, 49471, 59479, 10008, 9.459, 7.225,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage94-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage94/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage94-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage94-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage94-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage94-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage94.py`,
`logs/phase-tmpimage94-*.log`.
