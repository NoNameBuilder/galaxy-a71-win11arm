# TMPIMAGE40 audit — `tmp/phase-*` census #40 (REPORT ONLY)

Lane TMPIMAGE40. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage40/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage40-*.log`. Harness:
`scripts/test-tmpimage40.py`.

Sources read: `TMPIMAGE39-AUDIT.md` (29 dirs excl. own, 7 nonzero
7641169 B depth≤2 / 1366788193 B du, 22 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio fd10 17.006h / drivers2 18.511h /
pack10 17.010h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS49-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below, logs 3,
scratch PRESENT at probe snapshot; carried DF_FREE
8989331456 TMPIMAGE39 probe, 8993738752 TMPIMAGE38 probe,
8990584832 / 8990281728 ASSETS48 start/end,
8996335616 TMPIMAGE37 probe, 8999919616 ASSETS47 start,
9004142592 TMPIMAGE36 probe),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage40-census.log` (probe
2026-12-12T03:27:56+02:00, cutoff 2026-12-11T03:27:56+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
status47 audit PRESENT 44673 B logs 2 scratch PRESENT;
release38 audit ABSENT logs 1 scratch PRESENT;
hangsynth42 audit ABSENT logs 0 scratch ABSENT;
assets49 audit ABSENT logs 3 scratch PRESENT;
devsess5 audit PRESENT 19707 B logs 6 scratch ABSENT;
push136 audit ABSENT logs 0 scratch ABSENT;
health66 audit ABSENT logs 14 scratch PRESENT;
tmpimage40 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status47 phase-release38 phase-hangsynth42
phase-assets49 phase-devsess5 phase-push136 phase-health66
phase-tmpimage40.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
4 of 7 briefed excl. own (assets49/release38/status47 nonzero
ACTIVE, health66 zero ACTIVE; devsess5/hangsynth42/push136
no dir at snapshot; audits present for
status47/devsess5, absent for
release38/hangsynth42/assets49/push136/health66/tmpimage40,
as above).
Own `phase-tmpimage40` excluded from counts.
Churn TMPIMAGE39 probe (03:26:14) -> this probe (03:27:56):
`phase-assets48` 2190 B, `phase-health65` 15046 B,
`phase-push135` 0 B dirs gone (assets48/health65 were
briefed ACTIVE at 39; push135 was ACTIVE-UNKNOWN zero);
`phase-assets49` 2863 B, `phase-release38` 2292 B,
`phase-health66` 0 B present at snapshot (all briefed ACTIVE).
`phase-devsess5` seen in an initial listdir minutes before
the probe and gone at the probe snapshot. Volatile —
snapshot only.

Disk watch: census-live DF_FREE_LIVE 8994402304 at probe
(census log). TMPIMAGE39 probe token 8989331456, TMPIMAGE38
probe token 8993738752, ASSETS48 start token 8990584832 /
end token 8990281728, TMPIMAGE37 probe token 8996335616,
ASSETS47 start token 8999919616, TMPIMAGE36 probe token
9004142592 carried below in arithmetic.
Arithmetic: 8994402304-8989331456=5070848
Arithmetic: 8994402304-8993738752=663552
Arithmetic: 8994402304-8990584832=3817472
Arithmetic: 8994402304-8990281728=4120576
Arithmetic: 8994402304-8996335616=-1933312
Arithmetic: 8994402304-8999919616=-5517312
Arithmetic: 8994402304-9004142592=-9740288
Live free above TMPIMAGE39 probe by 5070848 B, above
TMPIMAGE38 probe by 663552 B; DF volatile, no per-lane
attribution, re-measure live before any build. Notable:
8994402304 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7629088
- NONZERO_TOTAL_BYTES_DU 1366776112
- ALL_PHASE_DU_TOTAL 1367098943
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-39 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage40` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (release38/hangsynth42/assets49/
devsess5/push136/health66/status47 + own — present as dir at
snapshot: assets49 (nonzero ACTIVE), health66 (zero ACTIVE),
release38 (nonzero ACTIVE), status47 (nonzero ACTIVE));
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

## Delta vs TMPIMAGE39

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (`tmp/phase-assets48` 2190,
`tmp/phase-health65` 15046, `tmp/phase-push135` 0 gone,
see below).
New at census snapshot: `phase-assets49` 2863 (ACTIVE briefed,
nonzero), `phase-release38` 2292 (ACTIVE briefed, nonzero),
`phase-health66` 0 (ACTIVE briefed, zero depth≤2).
Gone vs TMPIMAGE39 snapshot: `tmp/phase-assets48` 2190
(was ACTIVE), `phase-health65` 15046 (was ACTIVE),
`phase-push135` 0 (was ACTIVE-UNKNOWN zero).
Phase dirs excl. own 29 -> 29 (+0 net: +3 new -3 gone).
Depth≤2 nonzero total 7641169 -> 7629088 (-12081; gone
assets48 2190 + health65 15046, new assets49 2863 +
release38 2292).
Arithmetic: 7629088-7641169=-12081
Arithmetic: 1366776112-1366788193=-12081
Arithmetic: 1367098943-1367111024=-12081
Arithmetic: 29-29=0
Arithmetic: 7-7=0
Arithmetic: 22-22=0
Arithmetic: 1668659+11997+5816676+117808+2863+2292+8793=7629088
Arithmetic: 929689528+430722241+6232587+117808+2863+2292+8793=1366776112
Arithmetic: 1366776112+322831=1367098943
Arithmetic: 2863+2292-2190-15046=-12081
DU nonzero total 1366788193 -> 1366776112 (-12081). All-phase du
total 1367111024 -> 1367098943 (-12081). Zero count 22 -> 22
(depth≤2; assets48/health65 nonzero gone, push135 zero gone,
assets49/release38 nonzero new, health66 zero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 03:27:56. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.978h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 18.482h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.982h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 7.753h) |
| tmp/phase-assets49 | 2863 | 2863 | 1 | 2026-12-12T03:27:20+02:00 | 2026-12-12T03:27:20+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-health66 | 0 | 0 | 0 | 2026-12-12T03:27:06+02:00 | 2026-12-12T03:27:06+02:00 | ACTIVE (briefed in-flight, ZERO depth≤2) |
| tmp/phase-release38 | 2292 | 2292 | 1 | 2026-12-12T03:27:16+02:00 | 2026-12-12T03:27:16+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-status47 | 8793 | 8793 | 1 | 2026-12-12T03:24:58+02:00 | 2026-12-12T03:24:58+02:00 | ACTIVE (briefed in-flight) |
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

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
assets49/health66/release38/status47 at snapshot).
Nonzero depth≤2 total 7629088 B; nonzero `du -sb` total
1366776112 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367098943 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (7.753h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00 but newest 21:56:52;
every dir is <24h by both dir and newest measures, none crosses
cutoff 2026-12-11T03:27:56+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE39/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 03:27:56 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical + newest-identical to TMPIMAGE39 tokens
(untouched vs TMPIMAGE39); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 16.978 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 18.482 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.982 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T03:27:56+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.978h), before
2026-12-12T21:56:52+02:00 (drivers2, 18.482h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.982h). Live depth≤2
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
release38/hangsynth42/assets49/devsess5/push136/health66/
status47 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
winhostspec 21:20) — re-census then. Prior TMPIMAGE39 hours
17.006/18.511/17.010 at its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage40.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7629088,
NONZERO_TOTAL_BYTES_DU 1366776112, ALL_PHASE_DU_TOTAL 1367098943,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.978/18.482/16.982, prior 17.006/18.511/17.010,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status47 tmp/phase-release38
tmp/phase-hangsynth42 tmp/phase-assets49 tmp/phase-devsess5
tmp/phase-push136 tmp/phase-health66 tmp/phase-tmpimage40
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10 tmp/phase-ipa
tmp/phase-tmpimage39 tmp/phase-assets48 tmp/phase-health65
tmp/phase-push135 tmp/stockxbl/xbl.elf,
delta arithmetic 7629088-7641169=-12081,
1366776112-1366788193=-12081, 1367098943-1367111024=-12081,
29-29=0, 7-7=0, 22-22=0, 8994402304, 8989331456, 8993738752,
8990584832, 8990281728, 8996335616, 8999919616, 9004142592,
44673, 19707, REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage40-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage40/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage40-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage40-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage40-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage40-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage40.py`,
`logs/phase-tmpimage40-*.log`.
