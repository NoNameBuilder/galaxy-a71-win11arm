# TMPIMAGE51 audit — `tmp/phase-*` census #51 (REPORT ONLY)

Lane TMPIMAGE51. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage51/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage51-*.log`. Harness:
`scripts/test-tmpimage51.py`.

Sources read: `TMPIMAGE50-AUDIT.md` (29 dirs excl. own, 6 nonzero
7630865 B depth≤2 / 1366777889 B du at its snapshot, 23 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 16.570h /
drivers2 18.074h / pack10 16.574h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS58-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 19315 B,
logs 5, scratch PRESENT; carried DF_FREE tokens from TMPIMAGE50
probe 8523534336, TMPIMAGE49 probe 8529780736, TMPIMAGE48 probe
8536588288), live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage51-census.log` (probe
2026-12-12T03:54:34+02:00, cutoff 2026-12-11T03:54:34+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
release46 audit PRESENT 36815 logs 6 scratch ABSENT;
assets58 audit PRESENT 19315 logs 5 scratch PRESENT;
status55 audit PRESENT 46622 logs 1 scratch PRESENT;
pitgate5 audit PRESENT 7862 logs 1 scratch PRESENT;
shafix55 audit ABSENT logs 6 scratch PRESENT;
push143 audit ABSENT logs 0 scratch ABSENT;
hangsynth48 audit ABSENT logs 1 scratch PRESENT;
tmpimage51 audit ABSENT logs 1 scratch PRESENT;
tmpimage50 audit PRESENT 19309 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-release46 phase-assets58 phase-status55
phase-pitgate5 phase-shafix55 phase-push143 phase-hangsynth48
phase-tmpimage51.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
5 of 7 briefed excl. own (assets58 2651 ACTIVE,
hangsynth48 1605 ACTIVE, pitgate5 20 ACTIVE,
shafix55 101746 ACTIVE, status55 zero ACTIVE;
release46/push143 no dir at snapshot; audits present for
release46/assets58/status55/pitgate5/tmpimage50, absent for
shafix55/push143/hangsynth48/tmpimage51, as above).
Own `phase-tmpimage51` excluded from counts.
Churn TMPIMAGE50 probe (03:52:25) -> this probe (03:54:34):
`phase-assets57` 13596 B dir gone,
`phase-hangsynth47` 0 B dir gone,
`phase-health75` 0 B dir gone,
`phase-push142` 2129 B dir gone;
new `phase-assets58` 2651 B (ACTIVE briefed),
`phase-hangsynth48` 1605 B (ACTIVE briefed),
`phase-pitgate5` 20 B (ACTIVE briefed),
`phase-shafix55` 101746 B (ACTIVE briefed),
`phase-status55` 0 B (ACTIVE briefed) present at snapshot.
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8518135808 at probe
(census log). TMPIMAGE50 probe token 8523534336, TMPIMAGE49
probe token 8529780736, TMPIMAGE48 probe token 8536588288
carried here in arithmetic.
Arithmetic: 8518135808-8523534336=-5398528
Arithmetic: 8518135808-8529780736=-11644928
Arithmetic: 8518135808-8536588288=-18452480
Live free below TMPIMAGE50 probe by 5398528 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8518135808 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 8
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7721162
- NONZERO_TOTAL_BYTES_DU 1366868186
- ALL_PHASE_DU_TOTAL 1367191017
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-50 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage51` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (release46/assets58/status55/pitgate5/
shafix55/push143/hangsynth48 + own — present as dir
at snapshot: assets58 2651 ACTIVE,
hangsynth48 1605 ACTIVE, pitgate5 20 ACTIVE,
shafix55 101746 ACTIVE, status55 zero ACTIVE);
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

## Delta vs TMPIMAGE50

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged;
drivers2 depth≤2 newest this lane 21:56:52 equals guard newest,
see timing spec).
Gone vs TMPIMAGE50 snapshot: `tmp/phase-assets57` 13596,
`tmp/phase-hangsynth47` 0, `tmp/phase-health75` 0,
`tmp/phase-push142` 2129.
New at census snapshot: `phase-assets58` 2651 (ACTIVE briefed),
`phase-hangsynth48` 1605 (ACTIVE briefed),
`phase-pitgate5` 20 (ACTIVE briefed),
`phase-shafix55` 101746 (ACTIVE briefed),
`phase-status55` 0 (ACTIVE briefed).
Phase dirs excl. own 29 -> 30 (1 net: +5 new -4 gone).
Depth≤2 nonzero total 7630865 -> 7721162 (+90297; new assets58
+2651 + hangsynth48 +1605 + pitgate5 +20 + shafix55 +101746 +
status55 +0, gone assets57 +13596 + hangsynth47 +0 +
health75 +0 + push142 +2129,
net +90297).
Arithmetic: 7721162-7630865=90297
Arithmetic: 1366868186-1366777889=90297
Arithmetic: 1367191017-1367100720=90297
Arithmetic: 30-29=1
Arithmetic: 8-6=2
Arithmetic: 22-23=-1
Arithmetic: 2651+1605+20+101746=106022
Arithmetic: 13596+2129=15725
Arithmetic: 106022-15725=90297
Arithmetic: 1668659+11997+5816676+117808+2651+1605+20+101746=7721162
Arithmetic: 929689528+430722241+6232587+117808+2651+1605+20+101746=1366868186
Arithmetic: 1366868186+322831=1367191017
DU nonzero total 1366777889 -> 1366868186 (+90297). All-phase du
total 1367100720 -> 1367191017 (+90297). Zero count 23 -> 22
(depth≤2; assets57+push142 nonzero gone, hangsynth47+health75 zero
gone, assets58+hangsynth48+pitgate5+shafix55 nonzero new,
status55 zero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 03:54:34. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets58 | 2651 | 2651 | 1 | 2026-12-12T03:54:32+02:00 | 2026-12-12T03:54:32+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 18.038h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.534h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth48 | 1605 | 1605 | 1 | 2026-12-12T03:54:14+02:00 | 2026-12-12T03:54:14+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 8.197h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.538h remaining) |
| tmp/phase-pitgate5 | 20 | 20 | 1 | 2026-12-12T03:53:59+02:00 | 2026-12-12T03:53:59+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-shafix55 | 101746 | 101746 | 2 | 2026-12-12T03:54:19+02:00 | 2026-12-12T03:54:19+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status55 | 0 | 0 | 0 | 2026-12-12T03:53:14+02:00 | 2026-12-12T03:53:14+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
assets58/hangsynth48/pitgate5/shafix55/status55 at snapshot).
Nonzero depth≤2 total 7721162 B; nonzero `du -sb` total
1366868186 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367191017 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (8.197h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00, depth≤2 newest
21:56:52 (guard newest); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T03:54:34+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE50/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 03:54:34 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE50 tokens
(untouched vs TMPIMAGE50); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 16.534 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 18.038 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.538 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T03:54:34+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.534h), before
2026-12-12T21:56:52+02:00 (drivers2, 18.038h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.538h). Live depth≤2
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
release46/assets58/status55/pitgate5/shafix55/push143/
hangsynth48/tmpimage51 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE50 hours 16.570/18.074/16.574 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage51.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7721162,
NONZERO_TOTAL_BYTES_DU 1366868186, ALL_PHASE_DU_TOTAL 1367191017,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.534/18.038/16.538,
prior 16.570/18.074/16.574,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-release46
tmp/phase-assets58 tmp/phase-status55
tmp/phase-pitgate5 tmp/phase-shafix55 tmp/phase-push143
tmp/phase-hangsynth48 tmp/phase-tmpimage51
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-assets57
tmp/phase-hangsynth47 tmp/phase-health75 tmp/phase-push142
tmp/phase-tmpimage50 tmp/stockxbl/xbl.elf,
delta arithmetic 7721162-7630865=90297,
1366868186-1366777889=90297, 1367191017-1367100720=90297,
30-29=1, 8-6=2, 22-23=-1, 8518135808, 8523534336, 8529780736, 8536588288,
36815, 19315, 46622, 7862, 19309, 2651, 1605, 101746, 13596, 2129,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage51-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage51/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage51-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage51-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage51-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage51-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage51.py`,
`logs/phase-tmpimage51-*.log`.
