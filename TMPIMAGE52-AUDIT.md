# TMPIMAGE52 audit — `tmp/phase-*` census #52 (REPORT ONLY)

Lane TMPIMAGE52. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage52/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage52-*.log`. Harness:
`scripts/test-tmpimage52.py`.

Sources read: `TMPIMAGE51-AUDIT.md` (30 dirs excl. own, 8 nonzero
7721162 B depth≤2 / 1366868186 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 16.534h /
drivers2 18.038h / pack10 16.538h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS59-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 15864 B,
logs 5, scratch PRESENT; absent at an earlier 03:55 probe this
lane, present by census — volatile; carried DF_FREE tokens from
TMPIMAGE51 probe 8518135808, TMPIMAGE50 probe 8523534336,
TMPIMAGE49 probe 8529780736), live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage52-census.log` (probe
2026-12-12T03:56:16+02:00, cutoff 2026-12-11T03:56:16+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
release47 audit PRESENT 36490 logs 1 scratch PRESENT;
assets59 audit PRESENT 15864 logs 5 scratch PRESENT;
statusrc3 audit PRESENT 5035 logs 2 scratch PRESENT;
status56 audit ABSENT logs 0 scratch ABSENT;
pitgate5 audit PRESENT 8025 logs 6 scratch ABSENT;
push143 audit ABSENT logs 3 scratch ABSENT;
hangsynth48 audit ABSENT logs 1 scratch PRESENT;
tmpimage52 audit ABSENT logs 1 scratch PRESENT;
tmpimage51 audit PRESENT 18291 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-push143 phase-hangsynth48 phase-release47
phase-assets59 phase-statusrc3 phase-status56 phase-pitgate5
phase-tmpimage52.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
4 of 7 briefed excl. own (assets59 2446 ACTIVE,
hangsynth48 27459 ACTIVE, release47 zero ACTIVE,
statusrc3 2023 ACTIVE; push143/status56/pitgate5 no dir at
snapshot; audits present for release47/assets59/statusrc3/
pitgate5/tmpimage51, absent for status56/push143/hangsynth48/
tmpimage52, as above).
Own `phase-tmpimage52` excluded from counts.
Churn TMPIMAGE51 probe (03:54:34) -> this probe (03:56:16):
`phase-assets58` 2651 B dir gone,
`phase-pitgate5` 20 B dir gone,
`phase-shafix55` 101746 B dir gone,
`phase-status55` 0 B dir gone;
new `phase-assets59` 2446 B (ACTIVE briefed),
`phase-release47` 0 B (ACTIVE briefed),
`phase-statusrc3` 2023 B (ACTIVE briefed) present at snapshot;
`phase-hangsynth48` 1605 -> 27459 B (ACTIVE briefed, grew).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8513777664 at probe
(census log). TMPIMAGE51 probe token 8518135808, TMPIMAGE50
probe token 8523534336, TMPIMAGE49 probe token 8529780736
carried here in arithmetic.
Arithmetic: 8513777664-8518135808=-4358144
Arithmetic: 8513777664-8523534336=-9756672
Arithmetic: 8513777664-8529780736=-16003072
Arithmetic: 8513777664-8536588288=-22810624
Live free below TMPIMAGE51 probe by 4358144 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8513777664 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7647068
- NONZERO_TOTAL_BYTES_DU 1366794092
- ALL_PHASE_DU_TOTAL 1367116923
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-51 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage52` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (push143/hangsynth48/release47/assets59/
statusrc3/status56/pitgate5 + own — present as dir
at snapshot: assets59 2446 ACTIVE, hangsynth48 27459 ACTIVE,
release47 zero ACTIVE, statusrc3 2023 ACTIVE);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — now < crossing =
HOLD-not-stale (below), now past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed
ACTIVE this lane).

## Delta vs TMPIMAGE51

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged;
drivers2 depth≤2 newest this lane 21:56:52 equals guard newest,
see timing spec).
Gone vs TMPIMAGE51 snapshot: `tmp/phase-assets58` 2651,
`tmp/phase-pitgate5` 20, `tmp/phase-shafix55` 101746,
`tmp/phase-status55` 0.
New at census snapshot: `phase-assets59` 2446 (ACTIVE briefed),
`phase-release47` 0 (ACTIVE briefed),
`phase-statusrc3` 2023 (ACTIVE briefed);
`phase-hangsynth48` 1605 -> 27459 (ACTIVE briefed, +25854).
Phase dirs excl. own 30 -> 29 (1 net: +3 new -4 gone).
Depth≤2 nonzero total 7721162 -> 7647068 (-74094; new assets59
+2446 + release47 +0 + statusrc3 +2023 + hangsynth48 growth
+25854, gone assets58 +2651 + pitgate5 +20 +
shafix55 +101746 + status55 +0,
net -74094).
Arithmetic: 7647068-7721162=-74094
Arithmetic: 1366794092-1366868186=-74094
Arithmetic: 1367116923-1367191017=-74094
Arithmetic: 29-30=-1
Arithmetic: 7-8=-1
Arithmetic: 22-22=0
Arithmetic: 2651+20+101746=104417
Arithmetic: 2446+2023+25854=30323
Arithmetic: 30323-104417=-74094
Arithmetic: 27459-1605=25854
Arithmetic: 2446+2023+27459+1668659+11997+5816676+117808=7647068
Arithmetic: 929689528+430722241+6232587+117808+2446+27459+2023=1366794092
Arithmetic: 1366794092+322831=1367116923
DU nonzero total 1366868186 -> 1366794092 (-74094). All-phase du
total 1367191017 -> 1367116923 (-74094). Zero count 22 -> 22
(depth≤2; assets58+pitgate5+shafix55 nonzero gone, status55 zero
gone, assets59+statusrc3 nonzero new, release47 zero new,
hangsynth48 nonzero grew unchanged count).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 03:56:16. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets59 | 2446 | 2446 | 1 | 2026-12-12T03:56:14+02:00 | 2026-12-12T03:56:14+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 18.010h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.506h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth48 | 27459 | 27459 | 2 | 2026-12-12T03:55:42+02:00 | 2026-12-12T03:56:16+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 8.225h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.510h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-release47 | 0 | 0 | 0 | 2026-12-12T03:55:01+02:00 | 2026-12-12T03:55:01+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-statusrc3 | 2023 | 2023 | 1 | 2026-12-12T03:55:53+02:00 | 2026-12-12T03:55:53+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
assets59/hangsynth48/release47/statusrc3 at snapshot).
Nonzero depth≤2 total 7647068 B; nonzero `du -sb` total
1366794092 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367116923 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (8.225h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00, depth≤2 newest
21:56:52 (guard newest); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T03:56:16+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE51/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 03:56:16 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE51 tokens
(untouched vs TMPIMAGE51); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 16.506 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 18.010 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.510 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T03:56:16+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.506h), before
2026-12-12T21:56:52+02:00 (drivers2, 18.010h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.510h). Live depth≤2
newest+24h for fd10 is 2026-12-12T20:26:13+02:00 (24s before
guard crossing); drivers2 live depth≤2 newest+24h
2026-12-12T21:56:52+02:00 equals guard crossing (guard newest
21:56:52 now also seen at depth≤2); pack10 live crossing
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
push143/hangsynth48/release47/assets59/statusrc3/status56/
pitgate5/tmpimage52 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE51 hours 16.534/18.038/16.538 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage52.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7647068,
NONZERO_TOTAL_BYTES_DU 1366794092, ALL_PHASE_DU_TOTAL 1367116923,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.506/18.010/16.510,
prior 16.534/18.038/16.538,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-push143
tmp/phase-hangsynth48 tmp/phase-release47
tmp/phase-assets59 tmp/phase-statusrc3 tmp/phase-status56
tmp/phase-pitgate5 tmp/phase-tmpimage52
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-assets58
tmp/phase-pitgate5 tmp/phase-shafix55 tmp/phase-status55
tmp/phase-tmpimage51 tmp/stockxbl/xbl.elf,
delta arithmetic 7647068-7721162=-74094,
1366794092-1366868186=-74094, 1367116923-1367191017=-74094,
29-30=-1, 7-8=-1, 22-22=0, 8513777664, 8518135808, 8523534336, 8529780736, 8536588288,
36490, 15864, 5035, 8025, 18291, 2446, 27459, 2023, 2651, 101746,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage52-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage52/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage52-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage52-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage52-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage52-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage52.py`,
`logs/phase-tmpimage52-*.log`.
