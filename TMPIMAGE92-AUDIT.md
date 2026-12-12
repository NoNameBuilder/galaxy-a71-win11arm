# TMPIMAGE92 audit — `tmp/phase-*` census #92 (REPORT ONLY)

Lane TMPIMAGE92. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage92/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage92-*.log`. Harness:
`scripts/test-tmpimage92.py`.

Sources read: `TMPIMAGE91-AUDIT.md` (30 dirs excl. own, 6 nonzero
7621538 B depth≤2 / 1366768562 B du at its snapshot, 24 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.344h /
drivers2 16.848h / pack10 15.348h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS93-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 19020 B,
logs 5, scratch ABSENT; was 18821 B, logs 2, scratch PRESENT
at TMPIMAGE91 probe).
Primary evidence: `logs/phase-tmpimage92-census.log` (probe
2026-12-12T05:07:18+02:00, cutoff 2026-12-11T05:07:18+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status82 audit PRESENT 43752 logs 5 scratch ABSENT;
release76 audit PRESENT 27926 logs 0 scratch ABSENT;
hangsynth74 audit ABSENT logs 1 scratch PRESENT;
assets93 audit PRESENT 19020 logs 5 scratch ABSENT;
pitgate12 audit PRESENT 8580 logs 6 scratch ABSENT;
push176 audit ABSENT logs 0 scratch PRESENT;
shafix65 audit ABSENT logs 4 scratch PRESENT;
tmpimage92 audit ABSENT logs 1 scratch PRESENT;
tmpimage91 audit PRESENT 19521 logs 6 scratch ABSENT;
health104 audit PRESENT 16768 logs 18 scratch ABSENT;
stocksess13 audit PRESENT 11673 logs 5 scratch ABSENT.
ACTIVE_NAMES phase-status82 phase-release76
phase-hangsynth74 phase-assets93 phase-pitgate12
phase-push176 phase-shafix65 phase-tmpimage92.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
3 of 7 briefed excl. own (hangsynth74 0 ACTIVE briefed;
push176 41 ACTIVE briefed; shafix65 28144 ACTIVE briefed;
status82 no dir at snapshot (audit PRESENT 43752);
release76 no dir at snapshot (audit PRESENT 27926);
assets93 no dir at snapshot (audit PRESENT 19020);
pitgate12 no dir at snapshot (audit PRESENT 8580)).
Own `phase-tmpimage92` excluded from counts.
Churn TMPIMAGE91 probe (05:05:58) -> this probe (05:07:18):
`phase-assets93` 4467 B dir gone;
`phase-health104` 1931 B dir gone;
`phase-pitgate12` 0 B dir gone;
`phase-push175` 0 B dir gone;
`phase-status82` 0 B dir gone;
new `phase-devsess14` 0 B (ACTIVE-UNKNOWN);
new `phase-hangsynth74` 0 B (ACTIVE briefed);
new `phase-push176` 41 B (ACTIVE briefed);
new `phase-shafix65` 28144 B (ACTIVE briefed).
Churn volatile during census minutes — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8273416192 at probe
(census log). TMPIMAGE91 probe token 8279711744, TMPIMAGE90 probe token 8288002048, TMPIMAGE89 probe token 8288337920, TMPIMAGE88 probe token 8294342656, TMPIMAGE87 probe token 8302305280, TMPIMAGE86 probe token 8309407744, TMPIMAGE85 probe token 8316211200, TMPIMAGE84 probe token 8326676480, TMPIMAGE83 probe token 8327221248, TMPIMAGE82 probe token 8334594048, ASSETS90 start token 8302419968, ASSETS90 end token 8302047232, ASSETS91 start token 8293601280, ASSETS91 end token 8260710400, ASSETS93 start token 8284782592, ASSETS93 end token 8287694848 carried here in arithmetic (older tokens in TMPIMAGE91).
Arithmetic: 8273416192-8279711744=-6295552
Arithmetic: 8273416192-8288002048=-14585856
Arithmetic: 8273416192-8288337920=-14921728
Arithmetic: 8273416192-8294342656=-20926464
Arithmetic: 8273416192-8302305280=-28889088
Arithmetic: 8273416192-8309407744=-35991552
Arithmetic: 8273416192-8316211200=-42795008
Arithmetic: 8273416192-8326676480=-53260288
Arithmetic: 8273416192-8327221248=-53805056
Arithmetic: 8273416192-8334594048=-61177856
Arithmetic: 8273416192-8302419968=-29003776
Arithmetic: 8273416192-8302047232=-28631040
Arithmetic: 8273416192-8293601280=-20185088
Arithmetic: 8273416192-8260710400=12705792
Arithmetic: 8273416192-8284782592=-11366400
Arithmetic: 8273416192-8287694848=-14278656
Live free below TMPIMAGE91 probe by 6295552 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8273416192 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7643325
- NONZERO_TOTAL_BYTES_DU 1366790349
- ALL_PHASE_DU_TOTAL 1367113180
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-91 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2 and briefed `phase-hangsynth74` 0). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage92` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status82/release76/hangsynth74/assets93/pitgate12/push176/shafix65 + own — present as dir at snapshot: hangsynth74 0, push176 41, shafix65 28144);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-devsess14,
not briefed ACTIVE this lane; assets93/health104/pitgate12/push175/status82
gone vs TMPIMAGE91, devsess14/hangsynth74/push176/shafix65 new).

## Delta vs TMPIMAGE91

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE91:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE91 snapshot: `tmp/phase-assets93` 4467,
`tmp/phase-health104` 1931, `tmp/phase-pitgate12` 0,
`tmp/phase-push175` 0, `tmp/phase-status82` 0.
New at census snapshot: `phase-devsess14` 0 (ACTIVE-UNKNOWN),
`phase-hangsynth74` 0 (ACTIVE briefed),
`phase-push176` 41 (ACTIVE briefed), `phase-shafix65` 28144 (ACTIVE briefed).
Phase dirs excl. own 30 -> 29 (-1; -5 gone +4 new = -1).
Depth≤2 nonzero total 7621538 -> 7643325 (+21787; new push176 +41,
new shafix65 +28144, new devsess14 +0, new hangsynth74 +0,
gone assets93 -4467, gone health104 -1931, gone pitgate12 +0,
gone push175 +0, gone status82 +0, net +21787).
Arithmetic: 41+28144=28185
Arithmetic: 4467+1931=6398
Arithmetic: 28185-6398=21787
Arithmetic: 7643325-7621538=21787
Arithmetic: 1366790349-1366768562=21787
Arithmetic: 1367113180-1367091393=21787
Arithmetic: 29-30=-1
Arithmetic: 6-6=0
Arithmetic: 23-24=-1
Arithmetic: 11997+1668659+117808+5816676+41+28144=7643325
Arithmetic: 430722241+929689528+117808+6232587+41+28144=1366790349
Arithmetic: 1366790349+322831=1367113180
DU nonzero total 1366768562 -> 1366790349 (+21787). All-phase du
total 1367091393 -> 1367113180 (+21787). Zero count 24 -> 23
(depth≤2; gone zero pitgate12/push175/status82, gone nonzero
assets93/health104, new zero devsess14/hangsynth74, new nonzero
push176/shafix65).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:07:18. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-devsess14 | 0 | 0 | 0 | 2026-12-12T05:07:14+02:00 | 2026-12-12T05:07:14+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.826h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.322h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth74 | 0 | 0 | 0 | 2026-12-12T05:06:45+02:00 | 2026-12-12T05:06:45+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.409h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.326h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push176 | 41 | 41 | 1 | 2026-12-12T05:07:00+02:00 | 2026-12-12T05:07:00+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-shafix65 | 28144 | 28144 | 1 | 2026-12-12T05:07:17+02:00 | 2026-12-12T05:07:17+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
hangsynth74/push176/shafix65 at snapshot).
Nonzero depth≤2 total 7643325 B; nonzero `du -sb` total
1366790349 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367113180 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.409h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.174h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:07:18+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE91/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:07:18 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE91 tokens
(untouched vs TMPIMAGE91); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.322 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.826 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.326 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:07:18+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.322h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.826h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.326h). Live depth≤2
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
status82/release76/hangsynth74/assets93/pitgate12/push176/shafix65/tmpimage92 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE91 hours 15.344/16.848/15.348 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage92.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7643325,
NONZERO_TOTAL_BYTES_DU 1366790349, ALL_PHASE_DU_TOTAL 1367113180,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.322/16.826/15.326,
prior 15.344/16.848/15.348,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status82
tmp/phase-release76 tmp/phase-hangsynth74
tmp/phase-assets93 tmp/phase-pitgate12
tmp/phase-push176 tmp/phase-shafix65
tmp/phase-tmpimage92 tmp/phase-tmpimage91
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-push175 tmp/phase-health104
tmp/phase-devsess14 tmp/stockxbl/xbl.elf,
delta arithmetic 7643325-7621538=21787,
1366790349-1366768562=21787, 1367113180-1367091393=21787,
29-30=-1, 6-6=0, 23-24=-1,
41+28144=28185, 4467+1931=6398, 28185-6398=21787,
8273416192, 8279711744, 8288002048, 8288337920, 8294342656, 8302305280, 8309407744, 8316211200, 8326676480, 8327221248, 8334594048, 8302419968, 8302047232, 8293601280, 8260710400, 8284782592, 8287694848,
43752, 27926, 19020, 8580, 19521, 11673, 41, 28144, 21787, 6398, 28185, 9.409, 7.174,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage92-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage92/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage92-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage92-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage92-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage92-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage92.py`,
`logs/phase-tmpimage92-*.log`.
