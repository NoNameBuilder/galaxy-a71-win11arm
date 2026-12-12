# TMPIMAGE81 audit — `tmp/phase-*` census #81 (REPORT ONLY)

Lane TMPIMAGE81. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage81/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage81-*.log`. Harness:
`scripts/test-tmpimage81.py`.

Sources read: `TMPIMAGE80-AUDIT.md` (27 dirs excl. own, 6 nonzero
7628250 B depth≤2 / 1366775274 B du at its snapshot, 21 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.646h /
drivers2 17.150h / pack10 15.650h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS84-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below, logs 3,
scratch PRESENT; carried DF tokens TMPIMAGE80 probe 8348786688,
TMPIMAGE79 probe 8350412800, TMPIMAGE78 probe 8367316992,
ASSETS82 start 8361074688, ASSETS82 end 8359256064,
TMPIMAGE77 probe 8362643456, ASSETS81 start 8364392448,
ASSETS81 end 8364212224),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage81-census.log` (probe
2026-12-12T04:50:04+02:00, cutoff 2026-12-11T04:50:04+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
release67 audit PRESENT 30125 logs 5 scratch ABSENT;
hangsynth67 audit ABSENT logs 5 scratch ABSENT;
health94 audit PRESENT 14968 logs 18 scratch ABSENT;
devsess12 audit PRESENT 19183 logs 6 scratch ABSENT;
status76 audit ABSENT logs 1 scratch PRESENT;
assets84 audit ABSENT logs 3 scratch PRESENT;
push169 audit PRESENT 3902 logs 3 scratch ABSENT;
tmpimage81 audit ABSENT logs 1 scratch PRESENT;
tmpimage80 audit PRESENT 18303 logs 6 scratch ABSENT;
status75 audit PRESENT 49778 logs 5 scratch ABSENT.
ACTIVE_NAMES phase-release67 phase-hangsynth67 phase-health94
phase-devsess12 phase-status76 phase-assets84 phase-push169
phase-tmpimage81.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
2 of 7 briefed excl. own (assets84 2641 ACTIVE;
status76 5123 ACTIVE; release67 no dir at snapshot;
hangsynth67 no dir at snapshot; health94 no dir at snapshot;
devsess12 no dir at snapshot; push169 no dir at snapshot;
audits present for release67/health94/devsess12/push169/status75/tmpimage80,
absent for hangsynth67/status76/assets84/tmpimage81, as above).
Own `phase-tmpimage81` excluded from counts.
Churn TMPIMAGE80 probe (04:47:52) -> this probe (04:50:04):
`phase-status75` 13023 B dir gone;
`phase-push169` 87 B dir gone;
new `phase-assets84` 2641 B (ACTIVE briefed);
new `phase-status76` 5123 B (ACTIVE briefed);
new `phase-release68` 0 B (not briefed this lane).
Pre-census live probe (~04:48-04:49) also saw `phase-devsess12`
and `phase-hangsynth67` dirs; both ABSENT scratch by census
sibling snapshot (cleaned in intervening minutes).
Churn volatile during census minutes — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8339529728 at probe
(census log). TMPIMAGE80 probe token 8348786688, TMPIMAGE79 probe
token 8350412800, TMPIMAGE78 probe token 8367316992, ASSETS82
start token 8361074688, ASSETS82 end token 8359256064,
TMPIMAGE77 probe token 8362643456, ASSETS81 start token
8364392448, ASSETS81 end token 8364212224 carried here in
arithmetic (older tokens in TMPIMAGE80).
Arithmetic: 8339529728-8348786688=-9256960
Arithmetic: 8339529728-8350412800=-10883072
Arithmetic: 8339529728-8367316992=-27787264
Arithmetic: 8339529728-8361074688=-21544960
Arithmetic: 8339529728-8359256064=-19726336
Arithmetic: 8339529728-8362643456=-23113728
Arithmetic: 8339529728-8364392448=-24862720
Arithmetic: 8339529728-8364212224=-24682496
Live free below TMPIMAGE80 probe by 9256960 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8339529728 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7622904
- NONZERO_TOTAL_BYTES_DU 1366769928
- ALL_PHASE_DU_TOTAL 1367092759
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-80 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage81` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (release67/hangsynth67/health94/
devsess12/status76/assets84/push169 + own — present as dir at snapshot: assets84 2641,
status76 5123);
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
not briefed ACTIVE this lane; status75/push169 gone vs
TMPIMAGE80, assets84/status76 ACTIVE briefed new, release68
new zero not briefed).

## Delta vs TMPIMAGE80

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE80:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE80 snapshot: `tmp/phase-status75` 13023,
`tmp/phase-push169` 87.
New at census snapshot: `phase-assets84` 2641 (ACTIVE briefed),
`phase-status76` 5123 (ACTIVE briefed), `phase-release68` 0
(ACTIVE-UNKNOWN <24h, not briefed).
Phase dirs excl. own 27 -> 28 (-2 gone +3 new = +1).
Depth≤2 nonzero total 7628250 -> 7622904 (-5346; gone status75
-13023, gone push169 -87, new assets84 +2641, new status76 +5123,
new release68 +0, net -5346).
Arithmetic: 13023+87=13110
Arithmetic: 2641+5123=7764
Arithmetic: 13110-7764=5346
Arithmetic: 7622904-7628250=-5346
Arithmetic: 1366769928-1366775274=-5346
Arithmetic: 1367092759-1367098105=-5346
Arithmetic: 28-27=1
Arithmetic: 6-6=0
Arithmetic: 22-21=1
Arithmetic: 11997+1668659+117808+5816676+2641+5123=7622904
Arithmetic: 430722241+929689528+117808+6232587+2641+5123=1366769928
Arithmetic: 1366769928+322831=1367092759
DU nonzero total 1366775274 -> 1366769928 (-5346). All-phase du
total 1367098105 -> 1367092759 (-5346). Zero count 21 -> 22
(depth≤2; gone nonzero status75/push169, new nonzero
assets84/status76, new zero release68).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:50:04. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets84 | 2641 | 2641 | 1 | 2026-12-12T04:49:11+02:00 | 2026-12-12T04:49:11+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.113h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.609h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.122h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.613h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-release68 | 0 | 0 | 0 | 2026-12-12T04:49:32+02:00 | 2026-12-12T04:49:32+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status76 | 5123 | 5123 | 1 | 2026-12-12T04:48:53+02:00 | 2026-12-12T04:48:53+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
assets84/status76 at snapshot).
Nonzero depth≤2 total 7622904 B; nonzero `du -sb` total
1366769928 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367092759 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.122h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(6.887h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:50:04+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE80/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:50:04 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE80 tokens
(untouched vs TMPIMAGE80); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.609 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.113 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.613 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:50:04+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.609h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.113h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.613h). Live depth≤2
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
release67/hangsynth67/health94/devsess12/status76/assets84/push169/tmpimage81 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE80 hours 15.646/17.150/15.650 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage81.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7622904,
NONZERO_TOTAL_BYTES_DU 1366769928, ALL_PHASE_DU_TOTAL 1367092759,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.609/17.113/15.613,
prior 15.646/17.150/15.650,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-release67
tmp/phase-hangsynth67 tmp/phase-health94
tmp/phase-devsess12 tmp/phase-status76
tmp/phase-assets84 tmp/phase-push169
tmp/phase-tmpimage81 tmp/phase-tmpimage80
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-status75
tmp/phase-push169 tmp/phase-release68 tmp/phase-assets84
tmp/phase-status76
tmp/stockxbl/xbl.elf,
delta arithmetic 7622904-7628250=-5346,
1366769928-1366775274=-5346, 1367092759-1367098105=-5346,
28-27=1, 6-6=0, 22-21=1,
13023+87=13110, 2641+5123=7764, 13110-7764=5346,
8339529728, 8348786688, 8350412800, 8367316992, 8361074688, 8359256064, 8362643456, 8364392448, 8364212224,
30125, 14968, 19183, 3902, 18303, 49778, 13023, 87, 2641, 5123, 5346,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage81-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage81/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage81-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage81-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage81-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage81-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage81.py`,
`logs/phase-tmpimage81-*.log`.
