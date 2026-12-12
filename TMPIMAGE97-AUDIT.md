# TMPIMAGE97 audit — `tmp/phase-*` census #97 (REPORT ONLY)

Lane TMPIMAGE97. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage97/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage97-*.log`. Harness:
`scripts/test-tmpimage97.py`.

Sources read: `TMPIMAGE96-AUDIT.md` (31 dirs, 7 nonzero
7727293 B depth≤2 / 1366874317 B du at its snapshot, 24 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.218h /
drivers2 16.722h / pack10 15.222h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS98-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below, logs 1, scratch PRESENT;
`ASSETS97-AUDIT.md` PRESENT 18202 B, logs 8, scratch ABSENT
at same probe).
Primary evidence: `logs/phase-tmpimage97-census.log` (probe
2026-12-12T05:14:41+02:00, cutoff 2026-12-11T05:14:41+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status85 audit PRESENT 47711 logs 3 scratch ABSENT;
release79 audit PRESENT 28489 logs 2 scratch ABSENT;
hangsynth77 audit ABSENT logs 0 scratch ABSENT;
health108 audit ABSENT logs 13 scratch PRESENT;
assets98 audit ABSENT logs 1 scratch PRESENT;
pitgate13 audit PRESENT 8790 logs 1 scratch PRESENT;
push178 audit ABSENT logs 1 scratch PRESENT;
tmpimage97 audit ABSENT logs 1 scratch PRESENT;
tmpimage96 audit PRESENT 19676 logs 6 scratch ABSENT;
assets97 audit PRESENT 18202 logs 8 scratch ABSENT;
assets96 audit PRESENT 17756 logs 8 scratch ABSENT;
assets95 audit PRESENT 16802 logs 8 scratch ABSENT;
status84 audit PRESENT 45781 logs 5 scratch ABSENT;
release78 audit PRESENT 28631 logs 6 scratch ABSENT;
health107 audit PRESENT 18405 logs 18 scratch ABSENT;
stocksess14 audit PRESENT 11837 logs 5 scratch ABSENT;
push177 audit PRESENT 4027 logs 2 scratch ABSENT;
tmpimage95 audit PRESENT 18291 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-assets98 phase-hangsynth77 phase-health108
phase-pitgate13 phase-push178 phase-release79 phase-status85
phase-tmpimage97.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
4 of 7 briefed excl. own (health108 1104 ACTIVE briefed;
assets98 3039 ACTIVE briefed;
pitgate13 40 ACTIVE briefed;
push178 0 ACTIVE briefed;
status85 no dir at snapshot (audit PRESENT 47711);
release79 no dir at snapshot (audit PRESENT 28489);
hangsynth77 no dir at snapshot (audit ABSENT, logs 0)).
Own `phase-tmpimage97` excluded from counts.
Churn TMPIMAGE96 probe (05:13:32) -> this probe (05:14:41):
`phase-assets97` 2822 B, `phase-hangsynth76` 49409 B,
`phase-shafix66` 59922 B, `phase-status85` 0 B,
`phase-stocksess14` 0 B dirs gone;
new `phase-assets98` 3039 B, `phase-health108` 1104 B,
`phase-pitgate13` 40 B.
Churn volatile during census minutes — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8245940224 at probe
(census log). TMPIMAGE96 probe token 8254791680, TMPIMAGE95 probe token 8260595712, TMPIMAGE94 probe token 8264593408, TMPIMAGE93 probe token 8272564224, TMPIMAGE92 probe token 8273416192, ASSETS96 start token 8269012992, ASSETS96 end token 8262897664, ASSETS95 start token 8267870208, ASSETS95 end token 8267149312 carried here in arithmetic.
Arithmetic: 8245940224-8254791680=-8851456
Arithmetic: 8245940224-8260595712=-14655488
Arithmetic: 8245940224-8264593408=-18653184
Arithmetic: 8245940224-8272564224=-26624000
Arithmetic: 8245940224-8273416192=-27475968
Arithmetic: 8245940224-8269012992=-23072768
Arithmetic: 8245940224-8262897664=-16957440
Arithmetic: 8245940224-8267870208=-21929984
Arithmetic: 8245940224-8267149312=-21209088
Live free below TMPIMAGE96 probe by 8851456 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8245940224 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7619323
- NONZERO_TOTAL_BYTES_DU 1366766347
- ALL_PHASE_DU_TOTAL 1367089178
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-96 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage97` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status85/release79/hangsynth77/health108/assets98/pitgate13/push178 + own — present as dir at snapshot: health108 1104, assets98 3039, pitgate13 40, push178 0);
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
not briefed ACTIVE this lane; assets97/hangsynth76/shafix66/status85/stocksess14
gone vs TMPIMAGE96, assets98/health108/pitgate13 new).

## Delta vs TMPIMAGE96

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE96:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE96 snapshot: `tmp/phase-assets97` 2822,
`tmp/phase-hangsynth76` 49409, `tmp/phase-shafix66` 59922,
`tmp/phase-status85` 0, `tmp/phase-stocksess14` 0.
New at census snapshot: `phase-assets98` 3039,
`phase-health108` 1104, `phase-pitgate13` 40.
Phase dirs excl. own 31 -> 29 (-2; -5 gone +3 new = -2).
Depth≤2 nonzero total 7727293 -> 7619323 (-107970; new nonzero +4183,
gone assets97/hangsynth76/shafix66 -112153, net -107970).
Arithmetic: 3039+1104+40=4183
Arithmetic: 2822+49409+59922=112153
Arithmetic: 4183-112153=-107970
Arithmetic: 7619323-7727293=-107970
Arithmetic: 1366766347-1366874317=-107970
Arithmetic: 1367089178-1367197148=-107970
Arithmetic: 29-31=-2
Arithmetic: 7-7=0
Arithmetic: 22-24=-2
Arithmetic: 3039+11997+1668659+1104+117808+5816676+40=7619323
Arithmetic: 3039+430722241+929689528+1104+117808+6232587+40=1366766347
Arithmetic: 1366766347+322831=1367089178
DU nonzero total 1366874317 -> 1366766347 (-107970). All-phase du
total 1367197148 -> 1367089178 (-107970). Zero count 24 -> 22
(depth≤2; gone zero status85/stocksess14,
new nonzero assets98/health108/pitgate13, no new zero).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:14:41. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets98 | 3039 | 3039 | 1 | 2026-12-12T05:14:13+02:00 | 2026-12-12T05:14:13+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.703h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.199h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health108 | 1104 | 1104 | 1 | 2026-12-12T05:14:14+02:00 | 2026-12-12T05:14:16+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.532h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.203h remaining) |
| tmp/phase-pitgate13 | 40 | 40 | 2 | 2026-12-12T05:14:24+02:00 | 2026-12-12T05:14:24+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push178 | 0 | 0 | 0 | 2026-12-12T05:12:07+02:00 | 2026-12-12T05:12:07+02:00 | ACTIVE briefed (briefed in-flight; ZERO depth≤2) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
health108/assets98/pitgate13/push178 at snapshot).
Nonzero depth≤2 total 7619323 B; nonzero `du -sb` total
1366766347 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367089178 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.532h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.297h old); touch newest 2026-12-11T19:50:13+02:00 (9.408h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:14:41+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE96/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:14:41 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE96 tokens
(untouched vs TMPIMAGE96); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.199 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.703 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.203 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:14:41+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.199h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.703h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.203h). Live depth≤2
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
status85/release79/hangsynth77/health108/assets98/pitgate13/push178/tmpimage97 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE96 hours 15.218/16.722/15.222 at
its probe, TMPIMAGE95 hours 15.244/16.749/15.248 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage97.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7619323,
NONZERO_TOTAL_BYTES_DU 1366766347, ALL_PHASE_DU_TOTAL 1367089178,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.199/16.703/15.203,
prior 15.218/16.722/15.222, 15.244/16.749/15.248,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status85
tmp/phase-release79 tmp/phase-hangsynth77
tmp/phase-health108 tmp/phase-assets98
tmp/phase-pitgate13 tmp/phase-push178
tmp/phase-tmpimage97 tmp/phase-tmpimage96
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets97 tmp/phase-stocksess14
tmp/stockxbl/xbl.elf,
delta arithmetic 7619323-7727293=-107970,
1366766347-1366874317=-107970, 1367089178-1367197148=-107970,
29-31=-2, 7-7=0, 22-24=-2,
3039+1104+40=4183, 2822+49409+59922=112153, 4183-112153=-107970,
8245940224, 8254791680, 8260595712, 8264593408, 8272564224, 8273416192, 8269012992, 8262897664, 8267870208, 8267149312,
47711, 28489, 8790, 19676, 18202, 17756, 16802, 45781, 28631, 18405, 11837, 4027, 18291, 3039, 1104, 4183, 112153, -107970, 2822, 49409, 59922, 9.532, 9.408, 7.297,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage97-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage97/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage97-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage97-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage97-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage97-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage97.py`,
`logs/phase-tmpimage97-*.log`.
