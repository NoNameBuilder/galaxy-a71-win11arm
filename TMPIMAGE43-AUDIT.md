# TMPIMAGE43 audit — `tmp/phase-*` census #43 (REPORT ONLY)

Lane TMPIMAGE43. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage43/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage43-*.log`. Harness:
`scripts/test-tmpimage43.py`.

Sources read: `TMPIMAGE42-AUDIT.md` (30 dirs excl. own, 7 nonzero
7650845 B depth≤2 / 1366797869 B du, 23 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio fd10 16.876h / drivers2 18.380h /
pack10 16.879h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS51-AUDIT.md` sibling
snapshot-or-absent (PRESENT 18887 B at census probe below, logs 3,
scratch PRESENT at probe snapshot; carried DF_FREE
8976658432 ASSETS51 start / 8969986048 ASSETS51 end,
8995160064 ASSETS50 start / 8991375360 ASSETS50 end,
8995553280 TMPIMAGE41 probe, 8994402304 TMPIMAGE40 probe,
8990584832 / 8990281728 ASSETS48 start/end, 8999919616 ASSETS47
start),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage43-census.log` (probe
2026-12-12T03:37:05+02:00, cutoff 2026-12-11T03:37:05+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
release40 audit PRESENT 35672 logs 5 scratch ABSENT;
status49 audit PRESENT 43577 logs 6 scratch ABSENT;
push138 audit ABSENT logs 1 scratch PRESENT;
assets51 audit PRESENT 18887 logs 3 scratch PRESENT;
hangsynth43 audit ABSENT logs 4 scratch PRESENT;
phoneready5 audit PRESENT 7678 logs 0 scratch ABSENT;
health69 audit ABSENT logs 15 scratch PRESENT;
tmpimage43 audit ABSENT logs 1 scratch PRESENT;
tmpimage42 audit PRESENT 18832 logs 7 scratch ABSENT.
ACTIVE_NAMES phase-hangsynth43 phase-release40 phase-assets51
phase-push138 phase-status49 phase-phoneready5 phase-health69
phase-tmpimage43.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
4 of 7 briefed excl. own (hangsynth43/assets51/health69 nonzero
ACTIVE, push138 zero ACTIVE; release40/status49/phoneready5 no
dir at snapshot; audits present for
release40/status49/assets51/phoneready5,
absent for hangsynth43/push138/health69/tmpimage43, as above).
Own `phase-tmpimage43` excluded from counts.
Churn TMPIMAGE42 probe (03:34:05) -> this probe (03:37:05):
`phase-health68` 0 B, `phase-photorec4` 0 B,
`phase-status49` 7404 B dirs gone
(health68/photorec4 were ACTIVE-UNKNOWN, status49 was ACTIVE);
`phase-health69` 1285 B, `phase-push138` 0 B present at snapshot;
`phase-hangsynth43` 25670 -> 31174 B (+5504, still ACTIVE).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8968187904 at probe
(census log). TMPIMAGE42 probe token 8974204928, ASSETS51 start
token 8976658432 / end token 8969986048, ASSETS50 start token
8995160064 / end token 8991375360, TMPIMAGE41 probe token
8995553280, TMPIMAGE40 probe token 8994402304, TMPIMAGE39 probe
token 8989331456, TMPIMAGE38 probe token 8993738752, ASSETS48
start token 8990584832 / end token 8990281728, TMPIMAGE37 probe
token 8996335616, ASSETS47 start token 8999919616, TMPIMAGE36
probe token 9004142592 carried below in arithmetic.
Arithmetic: 8968187904-8974204928=-6017024
Arithmetic: 8968187904-8976658432=-8470528
Arithmetic: 8968187904-8969986048=-1798144
Arithmetic: 8968187904-8995160064=-26972160
Arithmetic: 8968187904-8991375360=-23187456
Arithmetic: 8968187904-8995553280=-27365376
Arithmetic: 8968187904-8994402304=-26214400
Arithmetic: 8968187904-8989331456=-21143552
Arithmetic: 8968187904-8993738752=-25550848
Arithmetic: 8968187904-8990584832=-22396928
Arithmetic: 8968187904-8990281728=-22093824
Arithmetic: 8968187904-8996335616=-28147712
Arithmetic: 8968187904-8999919616=-31731712
Arithmetic: 8968187904-9004142592=-35954688
Live free below TMPIMAGE42 probe by 6017024 B, below ASSETS51
start by 8470528 B; DF volatile, no per-lane attribution,
re-measure live before any build. Notable: 8968187904 token
carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7650230
- NONZERO_TOTAL_BYTES_DU 1366797254
- ALL_PHASE_DU_TOTAL 1367120085
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-42 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage43` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (hangsynth43/release40/assets51/
push138/status49/phoneready5/health69 + own — present as dir
at snapshot: hangsynth43 (nonzero ACTIVE), assets51 (nonzero
ACTIVE), health69 (nonzero ACTIVE), push138 (zero ACTIVE));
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

## Delta vs TMPIMAGE42

Guard trio + `phase-ipa` + `phase-muperfect` + `phase-assets51`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831,
`tmp/phase-assets51` 2631 du 2631 — all PRESENT-UNCHANGED
(dir mtimes + depth≤2 newest unchanged too).
New at census snapshot: `phase-health69` 1285 (ACTIVE
briefed, nonzero), `phase-push138` 0 (ACTIVE briefed, zero
depth≤2).
Changed: `phase-hangsynth43` 25670 -> 31174 (ACTIVE briefed,
+5504).
Gone vs TMPIMAGE42 snapshot: `tmp/phase-health68` 0
(was ACTIVE-UNKNOWN), `phase-photorec4` 0
(was ACTIVE-UNKNOWN), `phase-status49` 7404 (was ACTIVE).
Phase dirs excl. own 30 -> 29 (-1 net: +2 new -3 gone).
Depth≤2 nonzero total 7650845 -> 7650230 (-615; gone
status49 7404, new health69 1285, hangsynth43 +5504).
Arithmetic: 7650230-7650845=-615
Arithmetic: 1366797254-1366797869=-615
Arithmetic: 1367120085-1367120700=-615
Arithmetic: 29-30=-1
Arithmetic: 7-7=0
Arithmetic: 22-23=-1
Arithmetic: 31174-25670=5504
Arithmetic: 1668659+11997+5816676+117808+31174+1285+2631=7650230
Arithmetic: 929689528+430722241+6232587+117808+31174+1285+2631=1366797254
Arithmetic: 1366797254+322831=1367120085
Arithmetic: -7404+1285+5504=-615
DU nonzero total 1366797869 -> 1366797254 (-615). All-phase du
total 1367120700 -> 1367120085 (-615). Zero count 23 -> 22
(depth≤2; health68/photorec4 zero gone, push138 zero new,
status49 nonzero gone, health69 nonzero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 03:37:05. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.826h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 18.330h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.829h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 7.905h) |
| tmp/phase-hangsynth43 | 31174 | 31174 | 2 | 2026-12-12T03:36:08+02:00 | 2026-12-12T03:36:08+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-health69 | 1285 | 1285 | 1 | 2026-12-12T03:36:02+02:00 | 2026-12-12T03:36:02+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-assets51 | 2631 | 2631 | 1 | 2026-12-12T03:34:05+02:00 | 2026-12-12T03:34:05+02:00 | ACTIVE (briefed in-flight) |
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
| tmp/phase-push138 | 0 | 0 | 0 | 2026-12-12T03:35:08+02:00 | 2026-12-12T03:35:08+02:00 | ZERO (ACTIVE briefed in-flight) |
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
hangsynth43/assets51/health69/push138 at snapshot).
Nonzero depth≤2 total 7650230 B; nonzero `du -sb` total
1366797254 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367120085 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (7.905h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00 but newest 21:56:52;
every dir is <24h by both dir and newest measures, none crosses
cutoff 2026-12-11T03:37:05+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE42/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 03:37:05 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical + newest-identical to TMPIMAGE42 tokens
(untouched vs TMPIMAGE42); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 16.826 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 18.330 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.829 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T03:37:05+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.826h), before
2026-12-12T21:56:52+02:00 (drivers2, 18.330h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.829h). Live depth≤2
newest+24h for fd10 is 2026-12-12T20:26:13+02:00 (24s before
guard crossing, from a deeper newest file at TMPRECLAIM1);
drivers2/pack10 live crossings equal guard crossings. If a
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
hangsynth43/release40/assets51/push138/status49/phoneready5/
health69 unless superseded explicitly); G4 path ≠ tmp/stockxbl
and tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.
Token: reclaim-after-crossings+G1..G6

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(drivers2 dir 19:05:26 but guard newest 21:56:52, ipa 19:42:46,
touch 19:50:13, then fd10/pack10 20:26, checkfix 20:39,
winhostspec 21:20) — re-census then. Prior TMPIMAGE42 hours
16.876/18.380/16.879 at its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage43.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7650230,
NONZERO_TOTAL_BYTES_DU 1366797254, ALL_PHASE_DU_TOTAL 1367120085,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.826/18.330/16.829, prior 16.876/18.380/16.879,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-hangsynth43 tmp/phase-release40
tmp/phase-assets51 tmp/phase-push138 tmp/phase-status49
tmp/phase-phoneready5 tmp/phase-health69 tmp/phase-tmpimage43
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10 tmp/phase-ipa
tmp/phase-tmpimage42 tmp/phase-health68 tmp/phase-photorec4
tmp/stockxbl/xbl.elf,
delta arithmetic 7650230-7650845=-615,
1366797254-1366797869=-615, 1367120085-1367120700=-615,
29-30=-1, 7-7=0, 22-23=-1, 8968187904, 8974204928, 8976658432,
8969986048, 8995160064, 8991375360, 8995553280, 8994402304,
8989331456, 8993738752, 8990584832, 8990281728, 8996335616,
8999919616, 9004142592, 35672, 43577, 18887, 7678, 18832,
14097, 34344, 3762, REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage43-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage43/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage43-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage43-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage43-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage43-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage43.py`,
`logs/phase-tmpimage43-*.log`.
