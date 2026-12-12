# TMPIMAGE61 audit — `tmp/phase-*` census #61 (REPORT ONLY)

Lane TMPIMAGE61. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage61/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage61-*.log`. Harness:
`scripts/test-tmpimage61.py`.

Sources read: `TMPIMAGE60-AUDIT.md` (29 dirs excl. own, 7 nonzero
7625558 B depth≤2 / 1366772582 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 16.230h /
drivers2 17.734h / pack10 16.234h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS67-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 14211 B,
logs 8, scratch ABSENT; carried DF_FREE tokens from
TMPIMAGE60 probe 8465141760, TMPIMAGE59 probe 8466755584,
TMPIMAGE58 probe 8473686016, TMPIMAGE57 probe 8487600128,
TMPIMAGE56 probe 8495206400, TMPIMAGE55 probe 8500531200,
TMPIMAGE54 probe 8503881728, TMPIMAGE53 probe 8511963136,
TMPIMAGE52 probe 8513777664, TMPIMAGE51 probe 8518135808,
TMPIMAGE50 probe 8523534336, TMPIMAGE49 probe 8529780736),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage61-census.log` (probe
2026-12-12T04:13:57+02:00, cutoff 2026-12-11T04:13:57+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
hangsynth53 audit ABSENT logs 1 scratch PRESENT;
release53 audit PRESENT 31592 logs 5 scratch ABSENT (done);
release54 audit PRESENT 31592 logs 0 scratch PRESENT;
status63 audit ABSENT logs 0 scratch ABSENT;
phoneready8 audit PRESENT 8147 logs 6 scratch ABSENT;
assets67 audit PRESENT 14211 logs 8 scratch ABSENT;
health82 audit ABSENT logs 15 scratch PRESENT;
push153 audit ABSENT logs 2 scratch PRESENT;
tmpimage61 audit ABSENT logs 1 scratch PRESENT;
tmpimage60 audit PRESENT 19293 logs 6 scratch ABSENT;
status62 audit PRESENT 39520 logs 5 scratch ABSENT;
health81 audit PRESENT 16700 logs 18 scratch ABSENT.
ACTIVE_NAMES phase-release54 phase-hangsynth53
phase-status63 phase-phoneready8 phase-assets67
phase-health82 phase-push153 phase-tmpimage61.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
4 of 7 briefed excl. own (hangsynth53 29553 ACTIVE,
health82 zero ACTIVE, push153 zero ACTIVE,
release54 zero ACTIVE; status63/phoneready8/assets67
no dir at snapshot;
audits present for release54/phoneready8/assets67,
absent for hangsynth53/status63/health82/push153/tmpimage61,
as above).
Own `phase-tmpimage61` excluded from counts.
Churn TMPIMAGE60 probe (04:12:48) -> this probe (04:13:57):
`phase-assets67` 2336 B dir gone,
`phase-health81` 4455 B dir gone,
`phase-release53` 3627 B dir gone,
`phase-status62` 0 B dir gone;
new `phase-hangsynth53` 29553 B (ACTIVE briefed),
`phase-health82` 0 B (ACTIVE briefed),
`phase-push153` 0 B (ACTIVE briefed),
`phase-release54` 0 B (ACTIVE briefed).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8462839808 at probe
(census log). TMPIMAGE60 probe token 8465141760, TMPIMAGE59
probe token 8466755584, TMPIMAGE58 probe token 8473686016,
TMPIMAGE57 probe token 8487600128, TMPIMAGE56 probe token
8495206400 carried here in arithmetic (older tokens above).
Arithmetic: 8462839808-8465141760=-2301952
Arithmetic: 8462839808-8466755584=-3915776
Arithmetic: 8462839808-8473686016=-10846208
Live free below TMPIMAGE60 probe by 2301952 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8462839808 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7644693
- NONZERO_TOTAL_BYTES_DU 1366791717
- ALL_PHASE_DU_TOTAL 1367114548
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-60 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage61` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (release53done/release54/hangsynth53/
status63/phoneready8/assets67/health82/push153 + own — present as dir
at snapshot: hangsynth53 29553 ACTIVE, health82 zero ACTIVE,
push153 zero ACTIVE, release54 zero ACTIVE);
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

## Delta vs TMPIMAGE60

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE60:
drivers2 newest 2026-12-11T21:56:52+02:00 (`.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE60 snapshot: `tmp/phase-assets67` 2336,
`tmp/phase-health81` 4455,
`tmp/phase-release53` 3627, `tmp/phase-status62` 0.
New at census snapshot: `phase-hangsynth53` 29553 (ACTIVE briefed),
`phase-health82` 0 (ACTIVE briefed),
`phase-push153` 0 (ACTIVE briefed),
`phase-release54` 0 (ACTIVE briefed);
Phase dirs excl. own 29 -> 29 (+0 net: +4 new -4 gone).
Depth≤2 nonzero total 7625558 -> 7644693 (+19135; new hangsynth53
+29553 + health82 +0 + push153 +0 + release54 +0,
gone assets67 -2336 + health81 -4455 + release53 -3627 + status62 -0,
net +19135).
Arithmetic: 7644693-7625558=19135
Arithmetic: 1366791717-1366772582=19135
Arithmetic: 1367114548-1367095413=19135
Arithmetic: 29-29=0
Arithmetic: 5-7=-2
Arithmetic: 24-22=2
Arithmetic: 29553-2336-4455-3627=19135
Arithmetic: 11997+29553+1668659+117808+5816676=7644693
Arithmetic: 430722241+29553+929689528+117808+6232587=1366791717
Arithmetic: 1366791717+322831=1367114548
DU nonzero total 1366772582 -> 1366791717 (+19135). All-phase du
total 1367095413 -> 1367114548 (+19135). Zero count 22 -> 24
(depth≤2; status62 zero gone, health82+push153+release54 zero new, assets67+health81+release53 nonzero gone, hangsynth53 nonzero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:13:57. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.715h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.211h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth53 | 29553 | 29553 | 1 | 2026-12-12T04:13:40+02:00 | 2026-12-12T04:13:50+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-health82 | 0 | 0 | 0 | 2026-12-12T04:13:09+02:00 | 2026-12-12T04:13:09+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 8.520h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.215h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push153 | 0 | 0 | 0 | 2026-12-12T04:13:07+02:00 | 2026-12-12T04:13:07+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-release54 | 0 | 0 | 0 | 2026-12-12T04:13:51+02:00 | 2026-12-12T04:13:51+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
hangsynth53/health82/push153/release54 at snapshot).
Nonzero depth≤2 total 7644693 B; nonzero `du -sb` total
1366791717 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367114548 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (8.520h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(6.284h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:13:57+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE60/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:13:57 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE60 tokens
(untouched vs TMPIMAGE60); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 16.211 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.715 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.215 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:13:57+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.211h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.715h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.215h). Live depth≤2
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
hangsynth53/release54/status63/phoneready8/assets67/health82/
push153/tmpimage61 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE60 hours 16.230/17.734/16.234 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage61.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7644693,
NONZERO_TOTAL_BYTES_DU 1366791717, ALL_PHASE_DU_TOTAL 1367114548,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.211/17.715/16.215,
prior 16.230/17.734/16.234,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-release54
tmp/phase-hangsynth53 tmp/phase-status63
tmp/phase-phoneready8 tmp/phase-assets67
tmp/phase-health82 tmp/phase-push153 tmp/phase-tmpimage61
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-assets67
tmp/phase-health81 tmp/phase-release53
tmp/phase-status62 tmp/phase-tmpimage60 tmp/stockxbl/xbl.elf,
delta arithmetic 7644693-7625558=19135,
1366791717-1366772582=19135, 1367114548-1367095413=19135,
29-29=0, 5-7=-2, 24-22=2, 8462839808, 8465141760, 8466755584, 8473686016, 8487600128, 8495206400, 8500531200, 8503881728, 8511963136, 8513777664, 8518135808, 8523534336, 8529780736,
31592, 8147, 14211, 39520, 19293, 16700, 29553, 2336, 4455, 3627,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage61-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage61/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage61-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage61-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage61-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage61-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage61.py`,
`logs/phase-tmpimage61-*.log`.
