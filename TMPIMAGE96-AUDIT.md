# TMPIMAGE96 audit — `tmp/phase-*` census #96 (REPORT ONLY)

Lane TMPIMAGE96. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage96/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage96-*.log`. Harness:
`scripts/test-tmpimage96.py`.

Sources read: `TMPIMAGE95-AUDIT.md` (27 dirs, 6 nonzero
7631374 B depth≤2 / 1366778398 B du at its snapshot, 21 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.244h /
drivers2 16.749h / pack10 15.248h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS97-AUDIT.md` sibling
snapshot-or-absent (ABSENT at an early 05:13:03 probe, PRESENT
at census probe below, 18202 B, logs 3, scratch PRESENT;
`ASSETS96-AUDIT.md` PRESENT 17756 B, logs 8, scratch ABSENT
at same probe).
Primary evidence: `logs/phase-tmpimage96-census.log` (probe
2026-12-12T05:13:32+02:00, cutoff 2026-12-11T05:13:32+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status85 audit ABSENT logs 1 scratch PRESENT;
release78 audit PRESENT 28631 logs 6 scratch ABSENT;
hangsynth76 audit ABSENT logs 1 scratch PRESENT;
health107 audit PRESENT 18405 logs 18 scratch ABSENT;
assets97 audit PRESENT 18202 logs 3 scratch PRESENT;
stocksess14 audit PRESENT 11837 logs 1 scratch PRESENT;
push178 audit ABSENT logs 0 scratch PRESENT;
tmpimage96 audit ABSENT logs 1 scratch PRESENT;
tmpimage95 audit PRESENT 18291 logs 6 scratch ABSENT;
assets96 audit PRESENT 17756 logs 8 scratch ABSENT;
assets95 audit PRESENT 16802 logs 8 scratch ABSENT;
status84 audit PRESENT 45781 logs 5 scratch ABSENT;
release77 audit PRESENT 29714 logs 5 scratch ABSENT;
health106 audit PRESENT 15455 logs 19 scratch ABSENT;
stockready13 audit PRESENT 8652 logs 5 scratch ABSENT;
push177 audit PRESENT 4027 logs 2 scratch ABSENT;
tmpimage94 audit PRESENT 19882 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status85 phase-release78
phase-hangsynth76 phase-health107 phase-assets97
phase-stocksess14 phase-push178 phase-tmpimage96.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
5 of 7 briefed excl. own (status85 0 ACTIVE briefed;
hangsynth76 49409 ACTIVE briefed;
assets97 2822 ACTIVE briefed;
stocksess14 0 ACTIVE briefed;
push178 0 ACTIVE briefed;
release78 no dir at snapshot (audit PRESENT 28631);
health107 no dir at snapshot (audit PRESENT 18405)).
Own `phase-tmpimage96` excluded from counts.
Churn TMPIMAGE95 probe (05:11:57) -> this probe (05:13:32):
`phase-status84` 5728 B dir gone;
`phase-health107` 10506 B dir gone;
new `phase-assets97` 2822 B, `phase-hangsynth76` 49409 B,
`phase-push178` 0 B, `phase-shafix66` 59922 B (not briefed),
`phase-status85` 0 B, `phase-stocksess14` 0 B.
Churn volatile during census minutes — snapshot only
(e.g. status85 audit appeared and shafix66 dir gone by
05:13:39, after probe).

Disk watch: census-live DF_FREE_LIVE 8254791680 at probe
(census log). TMPIMAGE95 probe token 8260595712, TMPIMAGE94 probe token 8264593408, TMPIMAGE93 probe token 8272564224, TMPIMAGE92 probe token 8273416192, ASSETS96 start token 8269012992, ASSETS96 end token 8262897664, ASSETS95 start token 8267870208, ASSETS95 end token 8267149312 carried here in arithmetic.
Arithmetic: 8254791680-8260595712=-5804032
Arithmetic: 8254791680-8264593408=-9801728
Arithmetic: 8254791680-8272564224=-17772544
Arithmetic: 8254791680-8273416192=-18624512
Arithmetic: 8254791680-8269012992=-14221312
Arithmetic: 8254791680-8262897664=-8105984
Arithmetic: 8254791680-8267870208=-13078528
Arithmetic: 8254791680-8267149312=-12357632
Live free below TMPIMAGE95 probe by 5804032 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8254791680 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7727293
- NONZERO_TOTAL_BYTES_DU 1366874317
- ALL_PHASE_DU_TOTAL 1367197148
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-95 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage96` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status85/release78/hangsynth76/health107/assets97/stocksess14/push178 + own — present as dir at snapshot: status85 0, hangsynth76 49409, assets97 2822, stocksess14 0, push178 0);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa and phase-shafix66,
not briefed ACTIVE this lane; status84/health107
gone vs TMPIMAGE95, assets97/hangsynth76/push178/shafix66/status85/stocksess14 new).

## Delta vs TMPIMAGE95

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE95:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE95 snapshot: `tmp/phase-status84` 5728,
`tmp/phase-health107` 10506.
New at census snapshot: `phase-assets97` 2822,
`phase-hangsynth76` 49409, `phase-push178` 0,
`phase-shafix66` 59922, `phase-status85` 0,
`phase-stocksess14` 0.
Phase dirs excl. own 27 -> 31 (+4; -2 gone +6 new = +4).
Depth≤2 nonzero total 7631374 -> 7727293 (+95919; new nonzero +112153,
gone status84/health107 -16234, net +95919).
Arithmetic: 2822+49409+59922=112153
Arithmetic: 5728+10506=16234
Arithmetic: 112153-16234=95919
Arithmetic: 7727293-7631374=95919
Arithmetic: 1366874317-1366778398=95919
Arithmetic: 1367197148-1367101229=95919
Arithmetic: 31-27=4
Arithmetic: 7-6=1
Arithmetic: 24-21=3
Arithmetic: 11997+1668659+2822+49409+117808+5816676+59922=7727293
Arithmetic: 430722241+929689528+2822+49409+117808+6232587+59922=1366874317
Arithmetic: 1366874317+322831=1367197148
DU nonzero total 1366778398 -> 1366874317 (+95919). All-phase du
total 1367101229 -> 1367197148 (+95919). Zero count 21 -> 24
(depth≤2; gone nonzero status84/health107,
new zero push178/status85/stocksess14, new nonzero assets97/hangsynth76/shafix66).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:13:32. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets97 | 2822 | 2822 | 1 | 2026-12-12T05:12:55+02:00 | 2026-12-12T05:12:55+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.722h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.218h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth76 | 49409 | 49409 | 1 | 2026-12-12T05:13:21+02:00 | 2026-12-12T05:13:21+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.513h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.222h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push178 | 0 | 0 | 0 | 2026-12-12T05:12:07+02:00 | 2026-12-12T05:12:07+02:00 | ACTIVE briefed (briefed in-flight; ZERO depth≤2) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-shafix66 | 59922 | 59922 | 3 | 2026-12-12T05:13:28+02:00 | 2026-12-12T05:13:28+02:00 | ACTIVE-UNKNOWN (<24h, 0.001h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status85 | 0 | 0 | 0 | 2026-12-12T05:12:51+02:00 | 2026-12-12T05:12:51+02:00 | ACTIVE briefed (briefed in-flight; ZERO depth≤2) |
| tmp/phase-stocksess14 | 0 | 0 | 0 | 2026-12-12T05:13:03+02:00 | 2026-12-12T05:13:03+02:00 | ACTIVE briefed (briefed in-flight; ZERO depth≤2) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
status85/hangsynth76/assets97/stocksess14/push178 at snapshot).
Nonzero depth≤2 total 7727293 B; nonzero `du -sb` total
1366874317 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367197148 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.513h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.278h old); touch newest 2026-12-11T19:50:13+02:00 (9.389h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:13:32+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE95/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:13:32 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE95 tokens
(untouched vs TMPIMAGE95); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.218 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.722 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.222 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:13:32+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.218h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.722h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.222h). Live depth≤2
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
status85/release78/hangsynth76/health107/assets97/stocksess14/push178/tmpimage96 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE95 hours 15.244/16.749/15.248 at
its probe, TMPIMAGE94 hours 15.271/16.775/15.275 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage96.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7727293,
NONZERO_TOTAL_BYTES_DU 1366874317, ALL_PHASE_DU_TOTAL 1367197148,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.218/16.722/15.222,
prior 15.244/16.749/15.248, 15.271/16.775/15.275,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status85
tmp/phase-release78 tmp/phase-hangsynth76
tmp/phase-health107 tmp/phase-assets97
tmp/phase-stocksess14 tmp/phase-push178
tmp/phase-tmpimage96 tmp/phase-tmpimage95
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-shafix66 tmp/phase-status84
tmp/stockxbl/xbl.elf,
delta arithmetic 7727293-7631374=95919,
1366874317-1366778398=95919, 1367197148-1367101229=95919,
31-27=4, 7-6=1, 24-21=3,
2822+49409+59922=112153, 5728+10506=16234, 112153-16234=95919,
8254791680, 8260595712, 8264593408, 8272564224, 8273416192, 8269012992, 8262897664, 8267870208, 8267149312,
28631, 18405, 18202, 11837, 18291, 17756, 16802, 45781, 29714, 15455, 8652, 4027, 19882, 2822, 49409, 59922, 112153, 95919, 5728, 10506, 16234, 9.513, 9.389, 7.278,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage96-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage96/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage96-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage96-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage96-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage96-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage96.py`,
`logs/phase-tmpimage96-*.log`.
