# TMPIMAGE57 audit — `tmp/phase-*` census #57 (REPORT ONLY)

Lane TMPIMAGE57. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage57/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage57-*.log`. Harness:
`scripts/test-tmpimage57.py`.

Sources read: `TMPIMAGE56-AUDIT.md` (30 dirs excl. own, 8 nonzero
7699342 B depth≤2 / 1366846366 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 16.381h /
drivers2 17.886h / pack10 16.385h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS64-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below,
logs 3, scratch PRESENT; carried DF_FREE tokens from
TMPIMAGE56 probe 8495206400, TMPIMAGE55 probe 8500531200,
TMPIMAGE54 probe 8503881728, TMPIMAGE53 probe 8511963136,
TMPIMAGE52 probe 8513777664, TMPIMAGE51 probe 8518135808,
TMPIMAGE50 probe 8523534336),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage57-census.log` (probe
2026-12-12T04:05:07+02:00, cutoff 2026-12-11T04:05:07+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
push148 audit ABSENT logs 4 scratch ABSENT;
hangsynth51 audit ABSENT logs 1 scratch PRESENT;
relrc1 audit PRESENT 5931 logs 2 scratch PRESENT;
release51 audit ABSENT logs 0 scratch ABSENT;
status60 audit ABSENT logs 0 scratch ABSENT;
assets64 audit ABSENT logs 3 scratch PRESENT;
pitgate6 audit ABSENT logs 0 scratch ABSENT;
tmpimage57 audit ABSENT logs 1 scratch PRESENT;
tmpimage56 audit PRESENT 18795 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-push148 phase-hangsynth51 phase-relrc1
phase-release51 phase-status60 phase-assets64 phase-pitgate6
phase-tmpimage57.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
3 of 7 briefed excl. own (hangsynth51 zero ACTIVE,
relrc1 zero ACTIVE, assets64 2307 ACTIVE; push148/
release51/status60/pitgate6 no dir at snapshot;
audits present for relrc1/tmpimage56,
absent for push148/hangsynth51/release51/status60/assets64/
pitgate6/tmpimage57, as above).
Own `phase-tmpimage57` excluded from counts.
Pre-probe `ls` at 2026-12-12T04:04:55+02:00 still showed
`tmp/phase-push148/`; absent at probe 04:05:07 — volatile churn.
Churn TMPIMAGE56 probe (04:03:44) -> this probe (04:05:07):
`phase-assets63` 2202 B dir gone,
`phase-hangsynth50` 40504 B dir gone,
`phase-release50` 0 B dir gone,
`phase-shafix56` 35991 B dir gone,
`phase-status59` 5505 B dir gone;
new `phase-assets64` 2307 B (ACTIVE briefed),
`phase-hangsynth51` 0 B (ACTIVE briefed),
`phase-relrc1` 0 B (ACTIVE briefed).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8487600128 at probe
(census log). TMPIMAGE56 probe token 8495206400, TMPIMAGE55
probe token 8500531200, TMPIMAGE54 probe token 8503881728,
TMPIMAGE53 probe token 8511963136, TMPIMAGE52 probe token
8513777664, TMPIMAGE51 probe token 8518135808, TMPIMAGE50
probe token 8523534336 carried here in arithmetic.
Arithmetic: 8487600128-8495206400=-7606272
Arithmetic: 8487600128-8500531200=-12931072
Arithmetic: 8487600128-8503881728=-16281600
Arithmetic: 8487600128-8511963136=-24363008
Arithmetic: 8487600128-8513777664=-26177536
Arithmetic: 8487600128-8518135808=-30535680
Arithmetic: 8487600128-8523534336=-35934208
Arithmetic: 8487600128-8529780736=-42180608
Live free below TMPIMAGE56 probe by 7606272 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8487600128 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7617447
- NONZERO_TOTAL_BYTES_DU 1366764471
- ALL_PHASE_DU_TOTAL 1367087302
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-56 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage57` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (push148/hangsynth51/relrc1/release51/
status60/assets64/pitgate6 + own — present as dir
at snapshot: hangsynth51 zero ACTIVE, relrc1 zero ACTIVE,
assets64 2307 ACTIVE);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — now < crossing =
HOLD-not-stale (below), now past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane).

## Delta vs TMPIMAGE56

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Discrepancy vs TMPIMAGE56 newest reporting: this lane depth≤2
walk gives drivers2 newest 2026-12-11T19:05:43+02:00 (not
21:56:52; 21:56:52 is the deeper guard newest) and fd10
newest 2026-12-11T20:26:10+02:00 (not 20:26:13). Sizes/du/dir
mtimes identical either way; guard crossings below govern.
Gone vs TMPIMAGE56 snapshot: `tmp/phase-assets63` 2202,
`tmp/phase-hangsynth50` 40504, `tmp/phase-release50` 0,
`tmp/phase-shafix56` 35991, `tmp/phase-status59` 5505.
New at census snapshot: `phase-assets64` 2307 (ACTIVE briefed),
`phase-hangsynth51` 0 (ACTIVE briefed),
`phase-relrc1` 0 (ACTIVE briefed);
Phase dirs excl. own 30 -> 28 (2 net: +3 new -5 gone).
Depth≤2 nonzero total 7699342 -> 7617447 (-81895; new assets64
+2307 + hangsynth51 +0 + relrc1 +0,
gone assets63 -2202 + hangsynth50 -40504 +
release50 -0 + shafix56 -35991 + status59 -5505,
net -81895).
Arithmetic: 7617447-7699342=-81895
Arithmetic: 1366764471-1366846366=-81895
Arithmetic: 1367087302-1367169197=-81895
Arithmetic: 28-30=-2
Arithmetic: 5-8=-3
Arithmetic: 23-22=1
Arithmetic: 2307-2202-40504-35991-5505=-81895
Arithmetic: 2307+11997+1668659+117808+5816676=7617447
Arithmetic: 2307+430722241+929689528+117808+6232587=1366764471
Arithmetic: 1366764471+322831=1367087302
DU nonzero total 1366846366 -> 1366764471 (-81895). All-phase du
total 1367169197 -> 1367087302 (-81895). Zero count 22 -> 23
(depth≤2; assets63+hangsynth50+shafix56+status59 nonzero gone, release50 zero gone, assets64 nonzero new, hangsynth51+relrc1 zero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:05:07. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets64 | 2307 | 2307 | 1 | 2026-12-12T04:04:58+02:00 | 2026-12-12T04:04:58+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T19:05:43+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.863h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:10+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.358h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth51 | 0 | 0 | 0 | 2026-12-12T04:04:31+02:00 | 2026-12-12T04:04:31+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 8.373h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:02+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.362h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-relrc1 | 0 | 0 | 0 | 2026-12-12T04:04:56+02:00 | 2026-12-12T04:04:56+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
hangsynth51/relrc1/assets64 at snapshot).
Nonzero depth≤2 total 7617447 B; nonzero `du -sb` total
1366764471 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367087302 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
is also drivers2 2026-12-11T19:05:43+02:00 (8.998h old);
phase-ipa newest 2026-12-11T19:42:46+02:00 (8.373h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:05:07+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE56/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:05:07 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE56 tokens
(untouched vs TMPIMAGE56); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:10+02:00 | 16.358 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T19:05:43+02:00 | 17.863 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.362 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:05:07+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.358h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.863h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.362h). Live depth≤2
newest+24h for fd10 is 2026-12-12T20:26:10+02:00 (27s before
guard crossing); drivers2 live depth≤2 newest+24h
2026-12-12T19:05:43+02:00 is 2.851h before guard crossing
(guard 21:56:52 is the deeper newest, not seen at depth≤2
this lane — see discrepancy above); pack10 live crossing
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
push148/hangsynth51/relrc1/release51/status60/assets64/
pitgate6/tmpimage57 unless superseded explicitly); G4 path ≠ tmp/stockxbl
and tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.
Token: reclaim-after-crossings+G1..G6

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(drivers2 depth≤2 19:05:43, ipa 19:42:46, touch 19:50:13,
then fd10/pack10 20:26, checkfix 20:39, winhostspec 21:20,
drivers2 guard 21:56) —
re-census then. Prior TMPIMAGE56 hours 16.381/17.886/16.385 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage57.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7617447,
NONZERO_TOTAL_BYTES_DU 1366764471, ALL_PHASE_DU_TOTAL 1367087302,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.358/17.863/16.362,
prior 16.381/17.886/16.385,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-push148
tmp/phase-hangsynth51 tmp/phase-relrc1
tmp/phase-release51 tmp/phase-status60
tmp/phase-assets64 tmp/phase-pitgate6 tmp/phase-tmpimage57
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-assets63
tmp/phase-status59 tmp/phase-hangsynth50 tmp/phase-shafix56
tmp/phase-release50 tmp/phase-tmpimage56
tmp/stockxbl/xbl.elf,
delta arithmetic 7617447-7699342=-81895,
1366764471-1366846366=-81895, 1367087302-1367169197=-81895,
28-30=-2, 5-8=-3, 23-22=1, 8487600128, 8495206400, 8500531200, 8503881728, 8511963136, 8513777664, 8518135808, 8523534336, 8529780736,
5931, 18795, 2307, 2202, 40504, 5505, 35991,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage57-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage57/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage57-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage57-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage57-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage57-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage57.py`,
`logs/phase-tmpimage57-*.log`.
