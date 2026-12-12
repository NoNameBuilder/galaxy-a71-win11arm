# TMPIMAGE46 audit — `tmp/phase-*` census #46 (REPORT ONLY)

Lane TMPIMAGE46. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage46/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage46-*.log`. Harness:
`scripts/test-tmpimage46.py`.

Sources read: `TMPIMAGE45-AUDIT.md` (30 dirs excl. own, 8 nonzero
7676223 B depth≤2 / 1366823247 B du, 22 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio fd10 16.726h / drivers2 18.230h /
pack10 16.730h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS54-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below, logs 0, scratch
PRESENT; carried DF_FREE tokens from TMPIMAGE45:
8956813312 TMPIMAGE45 probe, 8962940928 TMPIMAGE44 probe,
8961400832 ASSETS52 start / 8960757760 ASSETS52 end,
8968187904 TMPIMAGE43 probe, 8974204928 TMPIMAGE42 probe),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage46-census.log` (probe
2026-12-12T03:44:21+02:00, cutoff 2026-12-11T03:44:21+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
release42 audit ABSENT logs 1 scratch PRESENT;
stocksess5 audit PRESENT 10091 logs 4 scratch ABSENT;
assets54 audit ABSENT logs 0 scratch PRESENT;
push139 audit PRESENT 3861 logs 4 scratch ABSENT;
hangsynth44 audit PRESENT 71871 logs 5 scratch ABSENT;
health71 audit PRESENT 14990 logs 16 scratch PRESENT;
status51 audit PRESENT 45293 logs 5 scratch ABSENT;
tmpimage46 audit ABSENT logs 1 scratch PRESENT;
tmpimage45 audit PRESENT 18042 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-release42 phase-stocksess5 phase-assets54
phase-push139 phase-hangsynth44 phase-health71 phase-status51
phase-tmpimage46.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
3 of 7 briefed excl. own (release42/health71 nonzero ACTIVE,
assets54 zero ACTIVE; push139/status51/stocksess5/hangsynth44
no dir at snapshot; audits present for
stocksess5/push139/hangsynth44/health71/status51,
absent for release42/assets54/tmpimage46, as above).
Own `phase-tmpimage46` excluded from counts.
Churn TMPIMAGE45 probe (03:43:02) -> this probe (03:44:21):
`phase-assets53` 2721 B dir gone,
`phase-hangsynth44` 35651 B dir gone,
`phase-status51` 6121 B dir gone,
`phase-push139` 0 B dir gone;
new `phase-assets54` 0 B (ACTIVE briefed),
`phase-release42` 22367 B (ACTIVE briefed) present at snapshot;
`phase-health71` 16590 -> 17151 B (+561, newest 03:44:00).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8548651008 at probe
(census log). TMPIMAGE45 probe token 8956813312, TMPIMAGE44
probe token 8962940928, ASSETS52 start token 8961400832 /
end token 8960757760, TMPIMAGE43 probe token 8968187904,
TMPIMAGE42 probe token 8974204928 carried here in arithmetic.
Arithmetic: 8548651008-8956813312=-408162304
Arithmetic: 8548651008-8962940928=-414289920
Arithmetic: 8548651008-8961400832=-412749824
Arithmetic: 8548651008-8960757760=-412106752
Arithmetic: 8548651008-8968187904=-419536896
Arithmetic: 8548651008-8974204928=-425553920
Live free below TMPIMAGE45 probe by 408162304 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8548651008 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7654658
- NONZERO_TOTAL_BYTES_DU 1366801682
- ALL_PHASE_DU_TOTAL 1367124513
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-45 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage46` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (release42/stocksess5/assets54/
push139/hangsynth44/health71/status51 + own — present as dir
at snapshot: release42/health71 nonzero ACTIVE,
assets54 zero ACTIVE);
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

## Delta vs TMPIMAGE45

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged;
drivers2 depth≤2 newest this lane 21:56:52 equals guard newest,
see timing spec).
Gone vs TMPIMAGE45 snapshot: `tmp/phase-assets53` 2721,
`tmp/phase-hangsynth44` 35651, `tmp/phase-status51` 6121,
`tmp/phase-push139` 0 (all ACTIVE/ACTIVE-UNKNOWN at TMPIMAGE45).
New at census snapshot: `phase-assets54` 0 (ACTIVE briefed),
`phase-release42` 22367 (ACTIVE briefed).
Changed: `phase-health71` 16590 -> 17151 (+561).
Phase dirs excl. own 30 -> 28 (-2 net: +2 new -4 gone).
Depth≤2 nonzero total 7676223 -> 7654658 (-21565; gone
-2721 -35651 -6121, new release42 +22367 + assets54 0,
health71 +561, net -21565).
Arithmetic: 7654658-7676223=-21565
Arithmetic: 1366801682-1366823247=-21565
Arithmetic: 1367124513-1367146078=-21565
Arithmetic: 28-30=-2
Arithmetic: 6-8=-2
Arithmetic: 22-22=0
Arithmetic: -2721-35651-6121+22367+561=-21565
Arithmetic: 1668659+11997+5816676+117808+22367+17151=7654658
Arithmetic: 929689528+430722241+6232587+117808+22367+17151=1366801682
Arithmetic: 1366801682+322831=1367124513
DU nonzero total 1366823247 -> 1366801682 (-21565). All-phase du
total 1367146078 -> 1367124513 (-21565). Zero count 22 -> 22
(depth≤2; push139 zero gone, assets54 zero new, 3 nonzero gone,
1 nonzero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 03:44:21. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.704h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 18.209h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.708h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 8.026h) |
| tmp/phase-release42 | 22367 | 22367 | 2 | 2026-12-12T03:44:17+02:00 | 2026-12-12T03:44:17+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-health71 | 17151 | 17151 | 2 | 2026-12-12T03:42:56+02:00 | 2026-12-12T03:44:00+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-assets54 | 0 | 0 | 0 | 2026-12-12T03:44:11+02:00 | 2026-12-12T03:44:11+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
release42/health71/assets54 at snapshot).
Nonzero depth≤2 total 7654658 B; nonzero `du -sb` total
1366801682 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367124513 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (8.026h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00, depth≤2 newest
21:56:52 (guard newest); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T03:44:21+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE45/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 03:44:21 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE45 tokens
(untouched vs TMPIMAGE45); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 16.704 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 18.209 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.708 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T03:44:21+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.704h), before
2026-12-12T21:56:52+02:00 (drivers2, 18.209h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.708h). Live depth≤2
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
release42/stocksess5/assets54/push139/hangsynth44/
health71/status51 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE45 hours 16.726/18.230/16.730 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage46.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7654658,
NONZERO_TOTAL_BYTES_DU 1366801682, ALL_PHASE_DU_TOTAL 1367124513,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.704/18.209/16.708, prior 16.726/18.230/16.730,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-release42
tmp/phase-stocksess5 tmp/phase-assets54 tmp/phase-push139
tmp/phase-hangsynth44 tmp/phase-health71 tmp/phase-status51
tmp/phase-tmpimage46 tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-assets53
tmp/phase-tmpimage45 tmp/stockxbl/xbl.elf,
delta arithmetic 7654658-7676223=-21565,
1366801682-1366823247=-21565, 1367124513-1367146078=-21565,
28-30=-2, 6-8=-2, 22-22=0, 8548651008, 8956813312, 8962940928,
8961400832, 8960757760, 8968187904, 8974204928,
10091, 3861, 71871, 14990, 45293, 18042, 2721, 35651, 6121,
22367, 17151, 16590,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage46-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage46/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage46-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage46-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage46-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage46-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage46.py`,
`logs/phase-tmpimage46-*.log`.
