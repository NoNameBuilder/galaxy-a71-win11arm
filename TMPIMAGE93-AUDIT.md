# TMPIMAGE93 audit — `tmp/phase-*` census #93 (REPORT ONLY)

Lane TMPIMAGE93. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage93/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage93-*.log`. Harness:
`scripts/test-tmpimage93.py`.

Sources read: `TMPIMAGE92-AUDIT.md` (29 dirs excl. own, 6 nonzero
7643325 B depth≤2 / 1366790349 B du at its snapshot, 23 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.322h /
drivers2 16.826h / pack10 15.326h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS93-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 19038 B,
logs 8, scratch ABSENT; was 19020 B, logs 5, scratch ABSENT
at TMPIMAGE92 probe).
Primary evidence: `logs/phase-tmpimage93-census.log` (probe
2026-12-12T05:08:43+02:00, cutoff 2026-12-11T05:08:43+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status83 audit ABSENT logs 1 scratch PRESENT;
release77 audit ABSENT logs 0 scratch ABSENT;
hangsynth74 audit ABSENT logs 2 scratch PRESENT;
health105 audit PRESENT 16232 logs 15 scratch PRESENT;
assets93 audit PRESENT 19038 logs 8 scratch ABSENT;
devsess14 audit PRESENT 19408 logs 6 scratch ABSENT;
push176 audit ABSENT logs 0 scratch PRESENT;
tmpimage93 audit ABSENT logs 1 scratch PRESENT;
tmpimage92 audit PRESENT 19809 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status83 phase-release77
phase-hangsynth74 phase-health105 phase-assets93
phase-devsess14 phase-push176 phase-tmpimage93.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
4 of 7 briefed excl. own (status83 6367 ACTIVE briefed;
hangsynth74 53071 ACTIVE briefed;
health105 0 ACTIVE briefed;
push176 41 ACTIVE briefed;
release77 no dir at snapshot (audit ABSENT);
assets93 no dir at snapshot (audit PRESENT 19038);
devsess14 no dir at snapshot (audit PRESENT 19408)).
Own `phase-tmpimage93` excluded from counts.
Churn TMPIMAGE92 probe (05:07:18) -> this probe (05:08:43):
`phase-devsess14` 0 B dir gone;
`phase-shafix65` 28144 B dir gone;
`phase-hangsynth74` 0 B -> 53071 B (ACTIVE briefed, grew);
new `phase-assets94` 0 B (ACTIVE-UNKNOWN);
new `phase-health105` 0 B (ACTIVE briefed);
new `phase-status83` 6367 B (ACTIVE briefed).
Churn volatile during census minutes — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8272564224 at probe
(census log). TMPIMAGE92 probe token 8273416192, TMPIMAGE91 probe token 8279711744, TMPIMAGE90 probe token 8288002048, TMPIMAGE89 probe token 8288337920, TMPIMAGE88 probe token 8294342656, TMPIMAGE87 probe token 8302305280, TMPIMAGE86 probe token 8309407744, TMPIMAGE85 probe token 8316211200, TMPIMAGE84 probe token 8326676480, TMPIMAGE83 probe token 8327221248, TMPIMAGE82 probe token 8334594048, ASSETS90 start token 8302419968, ASSETS90 end token 8302047232, ASSETS91 start token 8293601280, ASSETS91 end token 8260710400, ASSETS93 start token 8273739776, ASSETS93 end token 8273690624 carried here in arithmetic.
Arithmetic: 8272564224-8273416192=-851968
Arithmetic: 8272564224-8279711744=-7147520
Arithmetic: 8272564224-8288002048=-15437824
Arithmetic: 8272564224-8288337920=-15773696
Arithmetic: 8272564224-8294342656=-21778432
Arithmetic: 8272564224-8302305280=-29741056
Arithmetic: 8272564224-8309407744=-36843520
Arithmetic: 8272564224-8316211200=-43646976
Arithmetic: 8272564224-8326676480=-54112256
Arithmetic: 8272564224-8327221248=-54657024
Arithmetic: 8272564224-8334594048=-62029824
Arithmetic: 8272564224-8302419968=-29855744
Arithmetic: 8272564224-8302047232=-29483008
Arithmetic: 8272564224-8293601280=-21037056
Arithmetic: 8272564224-8260710400=11853824
Arithmetic: 8272564224-8284782592=-12218368
Arithmetic: 8272564224-8287694848=-15130624
Arithmetic: 8272564224-8273739776=-1175552
Arithmetic: 8272564224-8273690624=-1126400
Live free below TMPIMAGE92 probe by 851968 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8272564224 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7674619
- NONZERO_TOTAL_BYTES_DU 1366821643
- ALL_PHASE_DU_TOTAL 1367144474
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-92 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2 and briefed `phase-health105` 0). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage93` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status83/release77/hangsynth74/health105/assets93/devsess14/push176 + own — present as dir at snapshot: status83 6367, hangsynth74 53071, health105 0, push176 41);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-assets94,
not briefed ACTIVE this lane; devsess14/shafix65
gone vs TMPIMAGE92, assets94/health105/status83 new,
hangsynth74 grew 0 -> 53071).

## Delta vs TMPIMAGE92

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE92:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE92 snapshot: `tmp/phase-devsess14` 0,
`tmp/phase-shafix65` 28144.
New at census snapshot: `phase-assets94` 0 (ACTIVE-UNKNOWN),
`phase-health105` 0 (ACTIVE briefed),
`phase-status83` 6367 (ACTIVE briefed);
`phase-hangsynth74` 0 -> 53071 (ACTIVE briefed, grew);
`phase-push176` 41 unchanged.
Phase dirs excl. own 29 -> 30 (+1; -2 gone +3 new = +1).
Depth≤2 nonzero total 7643325 -> 7674619 (+31294; grew hangsynth74 +53071,
new status83 +6367, new assets94 +0, new health105 +0,
gone devsess14 -0, gone shafix65 -28144, net +31294).
Arithmetic: 53071+6367=59438
Arithmetic: 59438-28144=31294
Arithmetic: 7674619-7643325=31294
Arithmetic: 1366821643-1366790349=31294
Arithmetic: 1367144474-1367113180=31294
Arithmetic: 30-29=1
Arithmetic: 7-6=1
Arithmetic: 23-23=0
Arithmetic: 11997+1668659+117808+5816676+53071+41+6367=7674619
Arithmetic: 430722241+929689528+117808+6232587+53071+41+6367=1366821643
Arithmetic: 1366821643+322831=1367144474
DU nonzero total 1366790349 -> 1366821643 (+31294). All-phase du
total 1367113180 -> 1367144474 (+31294). Zero count 23 -> 23
(depth≤2; gone zero devsess14, gone nonzero shafix65, hangsynth74
zero->nonzero, new zero assets94/health105, new nonzero status83).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:08:43. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets94 | 0 | 0 | 0 | 2026-12-12T05:08:42+02:00 | 2026-12-12T05:08:42+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.802h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.298h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth74 | 53071 | 53071 | 2 | 2026-12-12T05:08:18+02:00 | 2026-12-12T05:08:18+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-health105 | 0 | 0 | 0 | 2026-12-12T05:07:59+02:00 | 2026-12-12T05:07:59+02:00 | ACTIVE briefed + ZERO (briefed in-flight) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.432h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.302h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push176 | 41 | 41 | 1 | 2026-12-12T05:07:00+02:00 | 2026-12-12T05:07:00+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status83 | 6367 | 6367 | 1 | 2026-12-12T05:07:45+02:00 | 2026-12-12T05:07:45+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
status83/hangsynth74/health105/push176 at snapshot).
Nonzero depth≤2 total 7674619 B; nonzero `du -sb` total
1366821643 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367144474 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.432h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.198h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:08:43+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE92/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:08:43 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE92 tokens
(untouched vs TMPIMAGE92); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.298 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.802 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.302 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:08:43+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.298h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.802h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.302h). Live depth≤2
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
status83/release77/hangsynth74/health105/assets93/devsess14/push176/tmpimage93 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE92 hours 15.322/16.826/15.326 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage93.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7674619,
NONZERO_TOTAL_BYTES_DU 1366821643, ALL_PHASE_DU_TOTAL 1367144474,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.298/16.802/15.302,
prior 15.322/16.826/15.326,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status83
tmp/phase-release77 tmp/phase-hangsynth74
tmp/phase-health105 tmp/phase-assets93
tmp/phase-devsess14 tmp/phase-push176
tmp/phase-tmpimage93 tmp/phase-tmpimage92
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-shafix65 tmp/phase-assets94
tmp/stockxbl/xbl.elf,
delta arithmetic 7674619-7643325=31294,
1366821643-1366790349=31294, 1367144474-1367113180=31294,
30-29=1, 7-6=1, 23-23=0,
53071+6367=59438, 59438-28144=31294,
8272564224, 8273416192, 8279711744, 8288002048, 8288337920, 8294342656, 8302305280, 8309407744, 8316211200, 8326676480, 8327221248, 8334594048, 8302419968, 8302047232, 8293601280, 8260710400, 8284782592, 8287694848, 8273739776, 8273690624,
16232, 19038, 19408, 19809, 6367, 53071, 31294, 59438, 9.432, 7.198,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage93-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage93/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage93-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage93-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage93-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage93-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage93.py`,
`logs/phase-tmpimage93-*.log`.
