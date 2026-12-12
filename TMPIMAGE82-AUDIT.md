# TMPIMAGE82 audit — `tmp/phase-*` census #82 (REPORT ONLY)

Lane TMPIMAGE82. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage82/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage82-*.log`. Harness:
`scripts/test-tmpimage82.py`.

Sources read: `TMPIMAGE81-AUDIT.md` (28 dirs excl. own, 6 nonzero
7622904 B depth≤2 / 1366769928 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.609h /
drivers2 17.113h / pack10 15.613h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS85-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below, logs 0,
scratch ABSENT; carried DF tokens TMPIMAGE81 probe 8339529728,
TMPIMAGE80 probe 8348786688, TMPIMAGE79 probe 8350412800,
TMPIMAGE78 probe 8367316992, ASSETS82 start 8361074688,
ASSETS82 end 8359256064, TMPIMAGE77 probe 8362643456,
ASSETS81 start 8364392448, ASSETS81 end 8364212224),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage82-census.log` (probe
2026-12-12T04:51:22+02:00, cutoff 2026-12-11T04:51:22+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status76 audit PRESENT 43125 logs 5 scratch ABSENT;
release69 audit ABSENT logs 1 scratch PRESENT;
hangsynth68 audit ABSENT logs 1 scratch PRESENT;
health95 audit PRESENT 15861 logs 16 scratch PRESENT;
outcomerc7 audit PRESENT 6376 logs 5 scratch ABSENT;
photorec10 audit ABSENT logs 0 scratch PRESENT;
assets85 audit ABSENT logs 0 scratch ABSENT;
push170 audit ABSENT logs 0 scratch PRESENT;
tmpimage82 audit ABSENT logs 1 scratch PRESENT;
tmpimage81 audit PRESENT 18887 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status76 phase-release69 phase-hangsynth68
phase-health95 phase-outcomerc7 phase-photorec10
phase-assets85 phase-push170 phase-tmpimage82.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
5 of 8 briefed excl. own (release69 0 ACTIVE;
hangsynth68 36322 ACTIVE; health95 16721 ACTIVE;
photorec10 2224 ACTIVE; push170 9343 ACTIVE;
status76 no dir at snapshot; outcomerc7 no dir at snapshot;
assets85 no dir at snapshot;
audits present for status76/health95/outcomerc7/tmpimage81,
absent for release69/hangsynth68/photorec10/assets85/push170/tmpimage82, as above).
Own `phase-tmpimage82` excluded from counts.
Churn TMPIMAGE81 probe (04:50:04) -> this probe (04:51:22):
`phase-assets84` 2641 B dir gone;
`phase-status76` 5123 B dir gone;
`phase-release68` 0 B dir gone;
new `phase-release69` 0 B (ACTIVE briefed);
new `phase-hangsynth68` 36322 B (ACTIVE briefed);
new `phase-health95` 16721 B (ACTIVE briefed);
new `phase-photorec10` 2224 B (ACTIVE briefed);
new `phase-push170` 9343 B (ACTIVE briefed).
Churn volatile during census minutes — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8334594048 at probe
(census log). TMPIMAGE81 probe token 8339529728, TMPIMAGE80 probe
token 8348786688, TMPIMAGE79 probe token 8350412800, TMPIMAGE78
probe token 8367316992, ASSETS82 start token 8361074688,
ASSETS82 end token 8359256064, TMPIMAGE77 probe token 8362643456,
ASSETS81 start token 8364392448, ASSETS81 end token 8364212224
carried here in arithmetic (older tokens in TMPIMAGE81).
Arithmetic: 8334594048-8339529728=-4935680
Arithmetic: 8334594048-8348786688=-14192640
Arithmetic: 8334594048-8350412800=-15818752
Arithmetic: 8334594048-8367316992=-32722944
Arithmetic: 8334594048-8361074688=-26480640
Arithmetic: 8334594048-8359256064=-24662016
Arithmetic: 8334594048-8362643456=-28049408
Arithmetic: 8334594048-8364392448=-29798400
Arithmetic: 8334594048-8364212224=-29618176
Live free below TMPIMAGE81 probe by 4935680 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8334594048 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 8
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7679750
- NONZERO_TOTAL_BYTES_DU 1366826774
- ALL_PHASE_DU_TOTAL 1367149605
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-81 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage82` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status76/release69/hangsynth68/
health95/outcomerc7/photorec10/assets85/push170 + own — present as dir at snapshot: release69 0,
hangsynth68 36322, health95 16721, photorec10 2224, push170 9343);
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
not briefed ACTIVE this lane; assets84/status76/release68
gone vs TMPIMAGE81, hangsynth68/health95/photorec10/push170/release69
ACTIVE briefed new).

## Delta vs TMPIMAGE81

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE81:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE81 snapshot: `tmp/phase-assets84` 2641,
`tmp/phase-status76` 5123, `tmp/phase-release68` 0.
New at census snapshot: `phase-release69` 0 (ACTIVE briefed),
`phase-hangsynth68` 36322 (ACTIVE briefed),
`phase-health95` 16721 (ACTIVE briefed),
`phase-photorec10` 2224 (ACTIVE briefed),
`phase-push170` 9343 (ACTIVE briefed).
Phase dirs excl. own 28 -> 30 (-3 gone +5 new = +2).
Depth≤2 nonzero total 7622904 -> 7679750 (+56846; gone assets84
-2641, gone status76 -5123, gone release68 +0, new release69 +0,
new hangsynth68 +36322, new health95 +16721, new photorec10
+2224, new push170 +9343, net +56846).
Arithmetic: 2641+5123=7764
Arithmetic: 36322+16721+2224+9343+0=64610
Arithmetic: 64610-7764=56846
Arithmetic: 7679750-7622904=56846
Arithmetic: 1366826774-1366769928=56846
Arithmetic: 1367149605-1367092759=56846
Arithmetic: 30-28=2
Arithmetic: 8-6=2
Arithmetic: 22-22=0
Arithmetic: 11997+1668659+117808+5816676+36322+16721+2224+9343=7679750
Arithmetic: 430722241+929689528+117808+6232587+36322+16721+2224+9343=1366826774
Arithmetic: 1366826774+322831=1367149605
DU nonzero total 1366769928 -> 1366826774 (+56846). All-phase du
total 1367092759 -> 1367149605 (+56846). Zero count 22 -> 22
(depth≤2; gone zero release68, new zero release69, gone nonzero
assets84/status76, new nonzero hangsynth68/health95/photorec10/push170).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:51:22. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.092h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.587h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth68 | 36322 | 36322 | 1 | 2026-12-12T04:51:01+02:00 | 2026-12-12T04:51:01+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-health95 | 16721 | 16721 | 2 | 2026-12-12T04:51:12+02:00 | 2026-12-12T04:51:12+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.143h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.591h remaining) |
| tmp/phase-photorec10 | 2224 | 2224 | 1 | 2026-12-12T04:51:20+02:00 | 2026-12-12T04:51:20+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push170 | 9343 | 9343 | 5 | 2026-12-12T04:51:04+02:00 | 2026-12-12T04:51:04+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-release69 | 0 | 0 | 0 | 2026-12-12T04:51:10+02:00 | 2026-12-12T04:51:10+02:00 | ZERO (ACTIVE briefed <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
release69/hangsynth68/health95/photorec10/push170 at snapshot).
Nonzero depth≤2 total 7679750 B; nonzero `du -sb` total
1366826774 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367149605 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.143h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(6.908h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:51:22+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE81/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:51:22 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE81 tokens
(untouched vs TMPIMAGE81); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.587 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.092 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.591 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:51:22+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.587h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.092h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.591h). Live depth≤2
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
status76/release69/hangsynth68/health95/outcomerc7/photorec10/assets85/push170/tmpimage82 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE81 hours 15.609/17.113/15.613 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage82.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7679750,
NONZERO_TOTAL_BYTES_DU 1366826774, ALL_PHASE_DU_TOTAL 1367149605,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.587/17.092/15.591,
prior 15.609/17.113/15.613,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status76
tmp/phase-release69 tmp/phase-hangsynth68
tmp/phase-health95 tmp/phase-outcomerc7
tmp/phase-photorec10 tmp/phase-assets85
tmp/phase-push170 tmp/phase-tmpimage82
tmp/phase-tmpimage81 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10 tmp/phase-ipa
tmp/phase-assets84 tmp/phase-status76
tmp/phase-release68 tmp/phase-hangsynth68
tmp/phase-health95 tmp/phase-photorec10
tmp/phase-push170 tmp/phase-release69
tmp/stockxbl/xbl.elf,
delta arithmetic 7679750-7622904=56846,
1366826774-1366769928=56846, 1367149605-1367092759=56846,
30-28=2, 8-6=2, 22-22=0,
2641+5123=7764, 36322+16721+2224+9343+0=64610, 64610-7764=56846,
8334594048, 8339529728, 8348786688, 8350412800, 8367316992, 8361074688, 8359256064, 8362643456, 8364392448, 8364212224,
43125, 15861, 6376, 18887, 2641, 5123, 36322, 16721, 2224, 9343, 56846, 64610, 7764,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage82-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage82/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage82-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage82-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage82-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage82-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage82.py`,
`logs/phase-tmpimage82-*.log`.
