# TMPIMAGE83 audit — `tmp/phase-*` census #83 (REPORT ONLY)

Lane TMPIMAGE83. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage83/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage83-*.log`. Harness:
`scripts/test-tmpimage83.py`.

Sources read: `TMPIMAGE82-AUDIT.md` (30 dirs excl. own, 8 nonzero
7679750 B depth≤2 / 1366826774 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.587h /
drivers2 17.092h / pack10 15.591h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS85-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, audit 19218,
logs 3, scratch PRESENT; carried DF tokens TMPIMAGE82 probe 8334594048,
ASSETS85 start 8333631488, TMPIMAGE81 probe 8339529728,
TMPIMAGE80 probe 8348786688, TMPIMAGE79 probe 8350412800,
TMPIMAGE78 probe 8367316992, ASSETS82 start 8361074688,
ASSETS82 end 8359256064, TMPIMAGE77 probe 8362643456,
ASSETS81 start 8364392448, ASSETS81 end 8364212224),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage83-census.log` (probe
2026-12-12T04:52:40+02:00, cutoff 2026-12-11T04:52:40+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status77 audit ABSENT logs 1 scratch PRESENT;
release69 audit PRESENT 30970 logs 1 scratch PRESENT;
assets85 audit PRESENT 19218 logs 3 scratch PRESENT;
health96 audit PRESENT 15468 logs 18 scratch ABSENT;
phoneready12 audit ABSENT logs 0 scratch ABSENT;
hangsynth69 audit ABSENT logs 0 scratch ABSENT;
push170 audit ABSENT logs 0 scratch PRESENT;
tmpimage83 audit ABSENT logs 1 scratch PRESENT;
tmpimage82 audit PRESENT 19737 logs 6 scratch ABSENT.
Extra queried: status76 audit PRESENT 43125 logs 5 scratch ABSENT;
health95 audit PRESENT 15861 logs 18 scratch ABSENT;
hangsynth68 audit ABSENT logs 6 scratch ABSENT;
photorec10 audit PRESENT 12158 logs 5 scratch ABSENT.
ACTIVE_NAMES phase-status77 phase-release69 phase-assets85
phase-health96 phase-phoneready12 phase-hangsynth69
phase-push170 phase-tmpimage83.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
4 of 7 briefed excl. own (release69 0 ACTIVE;
status77 7499 ACTIVE; assets85 2727 ACTIVE;
push170 10700 ACTIVE;
health96 no dir at snapshot;
phoneready12 no dir at snapshot; hangsynth69 no dir at snapshot;
audits present for release69/assets85/health96/tmpimage82,
absent for status77/phoneready12/hangsynth69/push170/tmpimage83, as above).
Own `phase-tmpimage83` excluded from counts.
Churn TMPIMAGE82 probe (04:51:22) -> this probe (04:52:40):
`phase-hangsynth68` 36322 B dir gone;
`phase-health95` 16721 B dir gone;
`phase-photorec10` 2224 B dir gone;
new `phase-assets85` 2727 B (ACTIVE briefed);
new `phase-status77` 7499 B (ACTIVE briefed);
`phase-push170` 9343 -> 10700 B (+1357).
health96 scratch was PRESENT at a 04:52:29 pre-probe check and
ABSENT at probe with audit landed — churn volatile during
census minutes — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8327221248 at probe
(census log). TMPIMAGE82 probe token 8334594048, ASSETS85 start
token 8333631488, TMPIMAGE81 probe token 8339529728, TMPIMAGE80 probe
token 8348786688, TMPIMAGE79 probe token 8350412800, TMPIMAGE78
probe token 8367316992, ASSETS82 start token 8361074688,
ASSETS82 end token 8359256064, TMPIMAGE77 probe token 8362643456,
ASSETS81 start token 8364392448, ASSETS81 end token 8364212224
carried here in arithmetic (older tokens in TMPIMAGE82).
Arithmetic: 8327221248-8334594048=-7372800
Arithmetic: 8327221248-8333631488=-6410240
Arithmetic: 8327221248-8339529728=-12308480
Arithmetic: 8327221248-8348786688=-21565440
Arithmetic: 8327221248-8350412800=-23191552
Arithmetic: 8327221248-8367316992=-40095744
Arithmetic: 8327221248-8361074688=-33853440
Arithmetic: 8327221248-8359256064=-32034816
Arithmetic: 8327221248-8362643456=-35422208
Arithmetic: 8327221248-8364392448=-37171200
Arithmetic: 8327221248-8364212224=-36990976
Live free below TMPIMAGE82 probe by 7372800 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8327221248 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7636066
- NONZERO_TOTAL_BYTES_DU 1366783090
- ALL_PHASE_DU_TOTAL 1367105921
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-82 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage83` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status77/release69/assets85/
health96/phoneready12/hangsynth69/push170 + own — present as dir at snapshot: release69 0,
status77 7499, assets85 2727, push170 10700);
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
not briefed ACTIVE this lane; hangsynth68/health95/photorec10
gone vs TMPIMAGE82, assets85/status77 ACTIVE briefed new).

## Delta vs TMPIMAGE82

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE82:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE82 snapshot: `tmp/phase-hangsynth68` 36322,
`tmp/phase-health95` 16721, `tmp/phase-photorec10` 2224.
New at census snapshot: `phase-assets85` 2727 (ACTIVE briefed),
`phase-status77` 7499 (ACTIVE briefed).
Grown: `phase-push170` 9343 -> 10700 (+1357, ACTIVE briefed).
Phase dirs excl. own 30 -> 29 (-3 gone +2 new = -1).
Depth≤2 nonzero total 7679750 -> 7636066 (-43684; gone hangsynth68
-36322, gone health95 -16721, gone photorec10 -2224, new assets85
+2727, new status77 +7499, push170 growth +1357, net -43684).
Arithmetic: 36322+16721+2224=55267
Arithmetic: 2727+7499=10226
Arithmetic: 10226+1357=11583
Arithmetic: 11583-55267=-43684
Arithmetic: 7636066-7679750=-43684
Arithmetic: 1366783090-1366826774=-43684
Arithmetic: 1367105921-1367149605=-43684
Arithmetic: 29-30=-1
Arithmetic: 7-8=-1
Arithmetic: 22-22=0
Arithmetic: 11997+1668659+117808+5816676+2727+7499+10700=7636066
Arithmetic: 430722241+929689528+117808+6232587+2727+7499+10700=1366783090
Arithmetic: 1366783090+322831=1367105921
DU nonzero total 1366826774 -> 1366783090 (-43684). All-phase du
total 1367149605 -> 1367105921 (-43684). Zero count 22 -> 22
(depth≤2; gone nonzero hangsynth68/health95/photorec10, new
nonzero assets85/status77, push170 stays nonzero).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:52:40. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets85 | 2727 | 2727 | 1 | 2026-12-12T04:51:45+02:00 | 2026-12-12T04:51:45+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.070h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.566h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.165h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.570h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push170 | 10700 | 10700 | 7 | 2026-12-12T04:52:05+02:00 | 2026-12-12T04:52:05+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-release69 | 0 | 0 | 0 | 2026-12-12T04:51:10+02:00 | 2026-12-12T04:51:10+02:00 | ZERO (ACTIVE briefed <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status77 | 7499 | 7499 | 1 | 2026-12-12T04:52:21+02:00 | 2026-12-12T04:52:21+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
release69/status77/assets85/push170 at snapshot).
Nonzero depth≤2 total 7636066 B; nonzero `du -sb` total
1366783090 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367105921 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.165h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(6.930h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:52:40+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE82/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:52:40 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE82 tokens
(untouched vs TMPIMAGE82); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.566 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.070 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.570 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:52:40+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.566h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.070h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.570h). Live depth≤2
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
status77/release69/assets85/health96/phoneready12/hangsynth69/push170/tmpimage83 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE82 hours 15.587/17.092/15.591 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage83.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7636066,
NONZERO_TOTAL_BYTES_DU 1366783090, ALL_PHASE_DU_TOTAL 1367105921,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.566/17.070/15.570,
prior 15.587/17.092/15.591,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status77
tmp/phase-release69 tmp/phase-assets85
tmp/phase-health96 tmp/phase-phoneready12
tmp/phase-hangsynth69 tmp/phase-push170
tmp/phase-tmpimage83 tmp/phase-tmpimage82
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-hangsynth68 tmp/phase-health95
tmp/phase-photorec10 tmp/stockxbl/xbl.elf,
delta arithmetic 7636066-7679750=-43684,
1366783090-1366826774=-43684, 1367105921-1367149605=-43684,
29-30=-1, 7-8=-1, 22-22=0,
36322+16721+2224=55267, 2727+7499=10226, 10226+1357=11583, 11583-55267=-43684,
8327221248, 8334594048, 8333631488, 8339529728, 8348786688, 8350412800, 8367316992, 8361074688, 8359256064, 8362643456, 8364392448, 8364212224,
30970, 19218, 15468, 19737, 43125, 15861, 12158, 36322, 16721, 2224, 2727, 7499, 10700, 9343, 1357, 55267, 10226, 11583, 43684, 9.165,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage83-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage83/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage83-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage83-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage83-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage83-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage83.py`,
`logs/phase-tmpimage83-*.log`.
