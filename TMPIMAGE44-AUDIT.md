# TMPIMAGE44 audit — `tmp/phase-*` census #44 (REPORT ONLY)

Lane TMPIMAGE44. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage44/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage44-*.log`. Harness:
`scripts/test-tmpimage44.py`.

Sources read: `TMPIMAGE43-AUDIT.md` (29 dirs excl. own, 7 nonzero
7650230 B depth≤2 / 1366797254 B du, 22 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio fd10 16.826h / drivers2 18.330h /
pack10 16.829h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS52-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below, logs 0,
scratch ABSENT; carried DF_FREE tokens from TMPIMAGE43:
8968187904 TMPIMAGE43 probe, 8974204928 TMPIMAGE42 probe,
8976658432 ASSETS51 start / 8969986048 ASSETS51 end,
8995160064 ASSETS50 start),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage44-census.log` (probe
2026-12-12T03:39:46+02:00, cutoff 2026-12-11T03:39:46+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
release41 audit PRESENT 35590 logs 1 scratch PRESENT;
status50 audit PRESENT 44770 logs 4 scratch ABSENT;
assets52 audit ABSENT logs 0 scratch ABSENT;
push138 audit PRESENT 3868 logs 6 scratch ABSENT;
phoneready5 audit PRESENT 7678 logs 7 scratch ABSENT;
health70 audit PRESENT 13778 logs 18 scratch ABSENT;
tmpimage44 audit ABSENT logs 1 scratch PRESENT;
tmpimage43 audit PRESENT 18735 logs 7 scratch ABSENT.
ACTIVE_NAMES phase-status50 phase-release41 phase-assets52
phase-push138 phase-phoneready5 phase-health70 phase-tmpimage44.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
1 of 6 briefed excl. own (release41 nonzero ACTIVE;
status50/assets52/push138/phoneready5/health70 no dir at
snapshot; audits present for
release41/status50/push138/phoneready5/health70,
absent for assets52/tmpimage44, as above).
Own `phase-tmpimage44` excluded from counts.
Churn TMPIMAGE43 probe (03:37:05) -> this probe (03:39:46):
`phase-hangsynth43` 31174 B, `phase-health69` 1285 B,
`phase-assets51` 2631 B, `phase-push138` 0 B dirs gone
(all were ACTIVE at TMPIMAGE43); `phase-release41` 5424 B
present at snapshot (ACTIVE briefed).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8962940928 at probe
(census log). TMPIMAGE43 probe token 8968187904, TMPIMAGE42
probe token 8974204928, ASSETS51 start token 8976658432 /
end token 8969986048, ASSETS50 start token 8995160064 carried
here in arithmetic.
Arithmetic: 8962940928-8968187904=-5246976
Arithmetic: 8962940928-8974204928=-11264000
Arithmetic: 8962940928-8976658432=-13717504
Arithmetic: 8962940928-8969986048=-7045120
Arithmetic: 8962940928-8995160064=-32219136
Live free below TMPIMAGE43 probe by 5246976 B, below
TMPIMAGE42 probe by 11264000 B; DF volatile, no per-lane
attribution, re-measure live before any build. Notable:
8962940928 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 26
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 21
- NONZERO_TOTAL_BYTES_DEPTH2 7620564
- NONZERO_TOTAL_BYTES_DU 1366767588
- ALL_PHASE_DU_TOTAL 1367090419
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-43 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (21; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage44` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status50/release41/assets52/
push138/phoneready5/health70 + own — present as dir
at snapshot: release41 (nonzero ACTIVE));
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

## Delta vs TMPIMAGE43

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged;
depth≤2 newest differs 5s fd10 / drivers2 deeper newest not
seen at depth≤2 this lane, see timing spec).
New at census snapshot: `phase-release41` 5424 (ACTIVE
briefed, nonzero).
Gone vs TMPIMAGE43 snapshot: `tmp/phase-hangsynth43` 31174
(was ACTIVE), `phase-health69` 1285 (was ACTIVE),
`phase-assets51` 2631 (was ACTIVE), `phase-push138` 0
(was ACTIVE).
Phase dirs excl. own 29 -> 26 (-3 net: +1 new -4 gone).
Depth≤2 nonzero total 7650230 -> 7620564 (-29666; gone
hangsynth43 31174 + health69 1285 + assets51 2631 = 35090,
new release41 +5424).
Arithmetic: 7620564-7650230=-29666
Arithmetic: 1366767588-1366797254=-29666
Arithmetic: 1367090419-1367120085=-29666
Arithmetic: 26-29=-3
Arithmetic: 5-7=-2
Arithmetic: 21-22=-1
Arithmetic: -31174-1285-2631+5424=-29666
Arithmetic: 1668659+11997+5816676+117808+5424=7620564
Arithmetic: 929689528+430722241+6232587+117808+5424=1366767588
Arithmetic: 1366767588+322831=1367090419
DU nonzero total 1366797254 -> 1366767588 (-29666). All-phase du
total 1367120085 -> 1367090419 (-29666). Zero count 22 -> 21
(depth≤2; push138 zero gone, no new zero dirs, 3 nonzero gone,
1 nonzero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 03:39:46. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:08+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.781h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T19:05:43+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 18.285h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.785h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 7.950h) |
| tmp/phase-release41 | 5424 | 5424 | 1 | 2026-12-12T03:38:45+02:00 | 2026-12-12T03:38:45+02:00 | ACTIVE (briefed in-flight) |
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
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:02+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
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

Totals: PHASE_DIRS_EXCL_OWN 26 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 21 depth≤2; briefed-ACTIVE dirs present
release41 at snapshot).
Nonzero depth≤2 total 7620564 B; nonzero `du -sb` total
1366767588 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367090419 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (7.950h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00, depth≤2 newest
19:05:43 (guard newest 21:56:52 deeper); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T03:39:46+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE43/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 03:39:46 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE43 tokens
(untouched vs TMPIMAGE43); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:08+02:00 | 16.781 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T19:05:43+02:00 | 18.285 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.785 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T03:39:46+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.781h), before
2026-12-12T21:56:52+02:00 (drivers2, 18.285h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.785h). Live depth≤2
newest+24h for fd10 is 2026-12-12T20:26:08+02:00 (29s before
guard crossing; TMPIMAGE43 depth≤2 newest 20:26:13, deeper
newest file at TMPRECLAIM1); drivers2 live depth≤2
newest+24h 2026-12-12T19:05:43+02:00 is well before guard
crossing (guard newest 21:56:52 deeper than depth≤2);
pack10 live crossing equals guard crossing. If a
future probe is past a crossing AND du/depth2/dir-mtime/
newest unchanged (untouched), that dir becomes STALE-SPEC
with guard sizes above (fd10 929689528, drivers2 430722241,
pack10 6232587, conditional total 1366644356); if touched,
re-time from new newest mtime.

Timing spec: re-census AFTER each crossing above before any
deletion decision. At execution all guards must pass or
verdict reverts to HOLD: G1 re-run `du -sb` == token size
(929689528 / 430722241 / 6232587); G2 now ≥ crossing AND
newest mtime unchanged (re-walk depth≤4-ish, TMPRECLAIM1
newest files); G3 recheck audits/logs <1h — stem still
matches no active lane (briefed set then-current, not
status50/release41/assets52/push138/phoneready5/
health70 unless superseded explicitly); G4 path ≠ tmp/stockxbl
and tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.
Token: reclaim-after-crossings+G1..G6

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(drivers2 depth≤2 newest 19:05:43 but guard newest 21:56:52,
ipa 19:42:46, touch 19:50:13, then fd10/pack10 20:26,
checkfix 20:39, winhostspec 21:20) — re-census then. Prior
TMPIMAGE43 hours 16.826/18.330/16.829 at its probe carried for
continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage44.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 26, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 21 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7620564,
NONZERO_TOTAL_BYTES_DU 1366767588, ALL_PHASE_DU_TOTAL 1367090419,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.781/18.285/16.785, prior 16.826/18.330/16.829,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status50 tmp/phase-release41
tmp/phase-assets52 tmp/phase-push138 tmp/phase-phoneready5
tmp/phase-health70 tmp/phase-tmpimage44
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10 tmp/phase-ipa
tmp/phase-tmpimage43 tmp/phase-hangsynth43 tmp/phase-health69
tmp/phase-assets51 tmp/stockxbl/xbl.elf,
delta arithmetic 7620564-7650230=-29666,
1366767588-1366797254=-29666, 1367090419-1367120085=-29666,
26-29=-3, 5-7=-2, 21-22=-1, 8962940928, 8968187904, 8974204928,
8976658432, 8969986048, 8995160064, 35590, 44770, 3868, 7678,
13778, 18735, REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage44-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage44/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage44-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage44-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage44-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage44-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage44.py`,
`logs/phase-tmpimage44-*.log`.
