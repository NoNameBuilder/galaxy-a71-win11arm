# TMPIMAGE117 audit — `tmp/phase-*` census #117 (REPORT ONLY)

Lane TMPIMAGE117. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage117/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage117-*.log`.
Harness: `scripts/test-tmpimage117.py`.

Sources read: `TMPIMAGE116-AUDIT.md` (28 dirs excl. own, 7 nonzero
7645683 B depth≤2 / 1366792707 B du at its snapshot, 21 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.660h /
drivers2 16.164h / pack10 14.664h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS114-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe this lane,
logs 0, scratch PRESENT; see below).
Primary evidence: `logs/phase-tmpimage117-census.log` (probe
2026-12-12T05:49:23+02:00, cutoff 2026-12-11T05:49:23+02:00;
end listdir re-check in same log 2026-12-12T05:49:24+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status100 audit ABSENT logs 1 scratch PRESENT;
release96 audit PRESENT 28462 logs 1 scratch PRESENT;
hangsynth90 audit ABSENT logs 0 scratch ABSENT;
health126 audit PRESENT 16628 logs 15 scratch PRESENT;
assets114 audit ABSENT logs 0 scratch PRESENT;
devsess19 audit ABSENT logs 0 scratch ABSENT;
push191 audit ABSENT logs 0 scratch PRESENT;
tmpimage117 audit ABSENT logs 1 scratch PRESENT (own);
status99 audit PRESENT 42598 logs 5 scratch ABSENT;
release95 audit PRESENT 27935 logs 5 scratch ABSENT;
hangsynth89 audit ABSENT logs 6 scratch ABSENT;
health125 audit PRESENT 19081 logs 18 scratch ABSENT;
assets113 audit PRESENT 25932 logs 8 scratch ABSENT;
stocksess18 audit PRESENT 13010 logs 5 scratch ABSENT;
tmpimage116 audit PRESENT 20512 logs 6 scratch ABSENT;
status98 audit PRESENT 44303 logs 5 scratch ABSENT.
ACTIVE_NAMES phase-status100 phase-release96 phase-hangsynth90 phase-health126 phase-assets114 phase-devsess19 phase-push191 phase-tmpimage117.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
5 of 7 briefed excl. own (status100 present 0 B;
release96 present 5451 B;
hangsynth90 no dir at snapshot;
health126 present 0 B;
assets114 present 3309 B;
devsess19 no dir at snapshot;
push191 present 21672 B).
Own `phase-tmpimage117` excluded from counts.
Churn TMPIMAGE116 probe (05:47:01) -> this probe scan (05:49:23):
`phase-assets114` 3309 B, `phase-health126` 0 B, `phase-status100` 0 B dirs new vs TMPIMAGE116 census;
`phase-status99` 9012 B gone vs TMPIMAGE116 census;
`phase-push191` 16080 -> 21672 B (+5592 B);
guard trio + ipa + muperfect unchanged;
ASSETS114 audit ABSENT at probe (logs 0, scratch PRESENT; sibling snapshot-or-absent).
Churn volatile during census minutes — snapshot only.
Endprobe churn 05:49:23 -> 05:49:24: no dir new/gone (30 -> 30 excl. own, listdir only);
sibling snapshots unchanged at endprobe (census log ENDSIBLING lines).

Disk watch: census-live DF_FREE_LIVE 8135680000 at probe
(census log). TMPIMAGE116 probe token 8139096064, TMPIMAGE115 probe token 8144433152 carried here in arithmetic.
Arithmetic: 8135680000-8139096064=-3416064
Arithmetic: 8135680000-8144433152=-8753152
Live free below TMPIMAGE116 probe by 3416064 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8135680000 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7645572
- NONZERO_TOTAL_BYTES_DU 1366792596
- ALL_PHASE_DU_TOTAL 1367115427
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8135680000

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-116 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage117` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status100/release96/hangsynth90/health126/assets114/devsess19/push191 + own — present as dir at snapshot: 5 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-hangsynth90/devsess19 briefed ACTIVE this lane but no dir at snapshot).

## Delta vs TMPIMAGE116

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE116:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE116 census snapshot: `phase-status99` 9012.
New at census snapshot scan: `phase-assets114` 3309, `phase-health126` 0, `phase-status100` 0.
Changed: `phase-push191` 16080 -> 21672 (+5592).
Phase dirs excl. own 28 -> 30 (+3 new -1 gone = +2; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7645683 -> 7645572 (-111; new nonzero +3309,
push191 growth +5592,
gone nonzero -9012,
net -111).
Arithmetic: 3309+5592=8901
Arithmetic: 8901-9012=-111
Arithmetic: 7645572-7645683=-111
Arithmetic: 1366792596-1366792707=-111
Arithmetic: 1367115427-1367115538=-111
Arithmetic: 30-28=2
Arithmetic: 7-7=0
Arithmetic: 23-21=2
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 7497332+117808=7615140
Arithmetic: 7615140+3309=7618449
Arithmetic: 7618449+21672=7640121
Arithmetic: 7640121+5451=7645572
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+3309=1366765473
Arithmetic: 1366765473+21672=1366787145
Arithmetic: 1366787145+5451=1366792596
Arithmetic: 1366792596+322831=1367115427
DU nonzero total 1366792707 -> 1366792596 (-111). All-phase du
total 1367115538 -> 1367115427 (-111). Zero count 21 -> 23
(depth≤2; new zero health126/status100, gone nonzero status99, new nonzero assets114, changed nonzero push191).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:49:23. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets114 | 3309 | 3309 | 1 | 2026-12-12T05:47:11+02:00 | 2026-12-12T05:47:11+02:00 | ACTIVE (briefed) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.125h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.620h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health126 | 0 | 0 | 0 | 2026-12-12T05:48:00+02:00 | 2026-12-12T05:48:00+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.110h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.624h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push191 | 21672 | 21672 | 2 | 2026-12-12T05:46:43+02:00 | 2026-12-12T05:47:12+02:00 | ACTIVE (briefed) |
| tmp/phase-release96 | 5451 | 5451 | 1 | 2026-12-12T05:46:53+02:00 | 2026-12-12T05:46:53+02:00 | ACTIVE (briefed) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status100 | 0 | 0 | 0 | 2026-12-12T05:49:17+02:00 | 2026-12-12T05:49:17+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth90, tmp/phase-devsess19 no dir at snapshot scan.
Endprobe churn: no dir change 30 -> 30 excl. own (listdir only); sibling snapshots unchanged.
ASSETS114 sibling audit ABSENT at probe (logs 0, scratch PRESENT); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
5 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7645572 B; nonzero `du -sb` total
1366792596 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367115427 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (10.733h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.110h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.875h old); touch newest 2026-12-11T19:50:13+02:00 (9.986h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:49:23+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE116/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:49:23 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE116 tokens
(untouched vs TMPIMAGE116); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.620 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.125 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.624 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:49:23+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.620h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.125h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.624h). Live depth≤2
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
status100/release96/hangsynth90/health126/assets114/devsess19/push191/tmpimage117 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE116 hours 14.660/16.164/14.664 at
its probe, TMPIMAGE115 hours 14.697/16.202/14.701 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage117.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7645572,
NONZERO_TOTAL_BYTES_DU 1366792596, ALL_PHASE_DU_TOTAL 1367115427,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.620/16.125/14.624,
prior 14.660/16.164/14.664,
prior 14.697/16.202/14.701,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status100
tmp/phase-release96 tmp/phase-hangsynth90
tmp/phase-health126 tmp/phase-assets114
tmp/phase-devsess19 tmp/phase-push191
tmp/phase-tmpimage117 tmp/phase-hangsynth90
tmp/phase-devsess19 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/stockxbl/xbl.elf,
delta arithmetic 7645572-7645683=-111,
1366792596-1366792707=-111, 1367115427-1367115538=-111,
30-28=2, 7-7=0, 23-21=2,
3309+5592=8901, 8901-9012=-111,
8135680000, 8139096064, 8144433152,
28462, 16628, 42598, 27935, 19081, 25932, 13010, 20512, 44303, 3309, 21672, 5592, 9012, 16080, 5451, 8901, -111, -3416064, -8753152, 10.110, 9.986, 7.875, 10.733, 0.037, 0.042, 0.036, 0.023, 0.002,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage117-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage117/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage117-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage117-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage117-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage117-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage117.py`,
`logs/phase-tmpimage117-*.log`.
