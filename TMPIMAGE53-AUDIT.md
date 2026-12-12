# TMPIMAGE53 audit — `tmp/phase-*` census #53 (REPORT ONLY)

Lane TMPIMAGE53. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage53/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage53-*.log`. Harness:
`scripts/test-tmpimage53.py`.

Sources read: `TMPIMAGE52-AUDIT.md` (29 dirs excl. own, 7 nonzero
7647068 B depth≤2 / 1366794092 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 16.506h /
drivers2 18.010h / pack10 16.510h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS60-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 14947 B,
logs 3, scratch PRESENT; absent at an earlier 03:57 probe this
lane, present by census — volatile; carried DF_FREE tokens from
TMPIMAGE52 probe 8513777664, TMPIMAGE51 probe 8518135808,
TMPIMAGE50 probe 8523534336), live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage53-census.log` (probe
2026-12-12T03:58:11+02:00, cutoff 2026-12-11T03:58:11+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
release47 audit PRESENT 36490 logs 6 scratch ABSENT;
status56 audit PRESENT 48536 logs 5 scratch ABSENT;
devsess7 audit PRESENT 18105 logs 6 scratch ABSENT;
health76 audit PRESENT 15578 logs 15 scratch PRESENT;
push144 audit ABSENT logs 2 scratch PRESENT;
assets60 audit PRESENT 14947 logs 3 scratch PRESENT;
hangsynth49 audit ABSENT logs 1 scratch PRESENT;
tmpimage53 audit ABSENT logs 1 scratch PRESENT;
tmpimage52 audit PRESENT 18255 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-release47 phase-status56 phase-devsess7
phase-health76 phase-push144 phase-assets60 phase-hangsynth49
phase-tmpimage53.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
4 of 7 briefed excl. own (assets60 2667 ACTIVE,
hangsynth49 zero ACTIVE, health76 zero ACTIVE,
push144 zero ACTIVE; release47/status56/devsess7 no dir at
snapshot; audits present for release47/status56/devsess7/
health76/assets60/tmpimage52, absent for push144/hangsynth48/
hangsynth49/tmpimage53, as above).
Own `phase-tmpimage53` excluded from counts.
Churn TMPIMAGE52 probe (03:56:16) -> this probe (03:58:11):
`phase-assets59` 2446 B dir gone,
`phase-hangsynth48` 27459 B dir gone,
`phase-statusrc3` 2023 B dir gone,
`phase-release47` 0 B dir gone;
new `phase-assets60` 2667 B (ACTIVE briefed),
`phase-hangsynth49` 0 B (ACTIVE briefed),
`phase-health76` 0 B (ACTIVE briefed),
`phase-push144` 0 B (ACTIVE briefed),
`phase-outcomerc2` 0 B (not briefed, ACTIVE-UNKNOWN) present at snapshot.
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8511963136 at probe
(census log). TMPIMAGE52 probe token 8513777664, TMPIMAGE51
probe token 8518135808, TMPIMAGE50 probe token 8523534336
carried here in arithmetic.
Arithmetic: 8511963136-8513777664=-1814528
Arithmetic: 8511963136-8518135808=-6172672
Arithmetic: 8511963136-8523534336=-11571200
Arithmetic: 8511963136-8529780736=-17817600
Live free below TMPIMAGE52 probe by 1814528 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8511963136 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7617807
- NONZERO_TOTAL_BYTES_DU 1366764831
- ALL_PHASE_DU_TOTAL 1367087662
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-52 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage53` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (release47/status56/devsess7/health76/
push144/assets60/hangsynth49 + own — present as dir
at snapshot: assets60 2667 ACTIVE, hangsynth49 zero ACTIVE,
health76 zero ACTIVE, push144 zero ACTIVE);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — now < crossing =
HOLD-not-stale (below), now past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-outcomerc2, not briefed
ACTIVE this lane).

## Delta vs TMPIMAGE52

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged;
drivers2 depth≤2 newest this lane 21:56:52 equals guard newest,
see timing spec).
Gone vs TMPIMAGE52 snapshot: `tmp/phase-assets59` 2446,
`tmp/phase-hangsynth48` 27459, `tmp/phase-statusrc3` 2023,
`tmp/phase-release47` 0.
New at census snapshot: `phase-assets60` 2667 (ACTIVE briefed),
`phase-hangsynth49` 0 (ACTIVE briefed),
`phase-health76` 0 (ACTIVE briefed),
`phase-push144` 0 (ACTIVE briefed),
`phase-outcomerc2` 0 (not briefed);
Phase dirs excl. own 29 -> 30 (1 net: +5 new -4 gone).
Depth≤2 nonzero total 7647068 -> 7617807 (-29261; new assets60
+2667 + hangsynth49 +0 + health76 +0 + push144 +0 +
outcomerc2 +0, gone assets59 +2446 + hangsynth48 +27459 +
statusrc3 +2023 + release47 +0,
net -29261).
Arithmetic: 7617807-7647068=-29261
Arithmetic: 1366764831-1366794092=-29261
Arithmetic: 1367087662-1367116923=-29261
Arithmetic: 30-29=1
Arithmetic: 5-7=-2
Arithmetic: 25-22=3
Arithmetic: 2446+27459+2023=31928
Arithmetic: 2667-31928=-29261
Arithmetic: 2667+11997+1668659+117808+5816676=7617807
Arithmetic: 2667+430722241+929689528+117808+6232587=1366764831
Arithmetic: 1366764831+322831=1367087662
DU nonzero total 1366794092 -> 1366764831 (-29261). All-phase du
total 1367116923 -> 1367087662 (-29261). Zero count 22 -> 25
(depth≤2; assets59+hangsynth48+statusrc3 nonzero gone, release47 zero
gone, assets60 nonzero new, hangsynth49+health76+push144+outcomerc2 zero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 03:58:11. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets60 | 2667 | 2667 | 1 | 2026-12-12T03:57:19+02:00 | 2026-12-12T03:57:19+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.978h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.474h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth49 | 0 | 0 | 0 | 2026-12-12T03:57:45+02:00 | 2026-12-12T03:57:45+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-health76 | 0 | 0 | 0 | 2026-12-12T03:57:02+02:00 | 2026-12-12T03:57:02+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 8.257h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-outcomerc2 | 0 | 0 | 0 | 2026-12-12T03:58:06+02:00 | 2026-12-12T03:58:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.478h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push144 | 0 | 0 | 0 | 2026-12-12T03:57:42+02:00 | 2026-12-12T03:57:42+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
assets60/hangsynth49/health76/push144 at snapshot).
Nonzero depth≤2 total 7617807 B; nonzero `du -sb` total
1366764831 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367087662 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (8.257h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00, depth≤2 newest
21:56:52 (guard newest); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T03:58:11+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE52/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 03:58:11 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE52 tokens
(untouched vs TMPIMAGE52); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 16.474 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.978 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.478 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T03:58:11+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.474h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.978h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.478h). Live depth≤2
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
release47/status56/devsess7/health76/push144/assets60/
hangsynth49/tmpimage53 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE52 hours 16.506/18.010/16.510 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage53.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7617807,
NONZERO_TOTAL_BYTES_DU 1366764831, ALL_PHASE_DU_TOTAL 1367087662,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.474/17.978/16.478,
prior 16.506/18.010/16.510,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-release47
tmp/phase-status56 tmp/phase-devsess7
tmp/phase-health76 tmp/phase-push144
tmp/phase-assets60 tmp/phase-hangsynth49 tmp/phase-tmpimage53
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-assets59
tmp/phase-hangsynth48 tmp/phase-statusrc3
tmp/phase-outcomerc2 tmp/phase-tmpimage52
tmp/stockxbl/xbl.elf,
delta arithmetic 7617807-7647068=-29261,
1366764831-1366794092=-29261, 1367087662-1367116923=-29261,
30-29=1, 5-7=-2, 25-22=3, 8511963136, 8513777664, 8518135808, 8523534336, 8529780736,
36490, 48536, 18105, 15578, 14947, 18255, 2667, 2446, 27459, 2023,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage53-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage53/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage53-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage53-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage53-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage53-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage53.py`,
`logs/phase-tmpimage53-*.log`.
