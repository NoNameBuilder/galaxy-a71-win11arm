# TMPIMAGE38 audit — `tmp/phase-*` census #38 (REPORT ONLY)

Lane TMPIMAGE38. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage38/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage38-*.log`. Harness:
`scripts/test-tmpimage38.py`.

Sources read: `TMPIMAGE37-AUDIT.md` (28 dirs excl. own, 7 nonzero
7668224 B depth≤2 / 1366815248 B du, 21 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio fd10 17.081h / drivers2 18.586h /
pack10 17.085h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS47-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 15474 B,
logs 3, scratch PRESENT at probe snapshot; carried DF_FREE
8999919616 ASSETS47 start / 8996335616 TMPIMAGE37 probe,
9002307584 ASSETS46 start / 9001795584 ASSETS46 end,
9000046592 STATUS46 live, 9004142592 TMPIMAGE36 probe,
9011712000 TMPIMAGE35 probe, 9014657024 TMPIMAGE34 probe,
9012002816 STATUS45 live),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage38-census.log` (probe
2026-12-12T03:24:13+02:00, cutoff 2026-12-11T03:24:13+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
push133 audit PRESENT 4020 B logs 4 scratch ABSENT;
status46 audit PRESENT 40355 B logs 5 scratch ABSENT;
release37 audit ABSENT logs 1 scratch PRESENT;
assets47 audit PRESENT 15474 B logs 3 scratch PRESENT;
hangsynth41 audit ABSENT logs 0 scratch ABSENT;
stocksess4 audit PRESENT 9835 B logs 4 scratch ABSENT;
statusrc2 audit PRESENT 5355 B logs 7 scratch ABSENT;
tmpimage38 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-push133 phase-status46 phase-release37
phase-assets47 phase-hangsynth41 phase-stocksess4
phase-statusrc2 phase-tmpimage38.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
2 of 7 briefed excl. own (assets47/release37 present;
push133/status46/hangsynth41/stocksess4/statusrc2 no dir at snapshot;
audits present for push133/status46/assets47/stocksess4/statusrc2,
absent for release37/hangsynth41, as above).
Own `phase-tmpimage38` excluded from counts.
Churn TMPIMAGE37 probe (03:21:44) -> this probe (03:24:13):
`phase-hangsynth40` 41601 B, `phase-push133` 3152 B,
`phase-status46` 8331 B dirs gone (hangsynth40/status46 were
briefed ACTIVE at 37, push133 ACTIVE-UNKNOWN);
`phase-assets47` 2509 B, `phase-release37` 0 B,
`phase-pitgate3` 0 B present at snapshot (assets47/release37
briefed ACTIVE; pitgate3 not briefed, ACTIVE-UNKNOWN, appeared
during census minutes). Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8993738752 at probe
(census log). TMPIMAGE37 probe token 8996335616, ASSETS47 start
token 8999919616, TMPIMAGE36 probe token 9004142592, ASSETS46
start token 9002307584 / end token 9001795584, STATUS46 live
token 9000046592, TMPIMAGE35 probe token 9011712000,
TMPIMAGE34 probe token 9014657024, STATUS45 live token
9012002816 carried below in arithmetic.
Arithmetic: 8993738752-8996335616=-2596864
Arithmetic: 8993738752-8999919616=-6180864
Arithmetic: 8993738752-9004142592=-10403840
Arithmetic: 8993738752-9002307584=-8568832
Arithmetic: 8993738752-9001795584=-8056832
Arithmetic: 8993738752-9000046592=-6307840
Arithmetic: 8993738752-9011712000=-17973248
Arithmetic: 8993738752-9014657024=-20918272
Arithmetic: 8993738752-9012002816=-18264064
Live free below TMPIMAGE37 probe by 2596864 B, below ASSETS47
start by 6180864 B; DF volatile, no per-lane attribution,
re-measure live before any build. Notable: 8993738752 token
carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7617649
- NONZERO_TOTAL_BYTES_DU 1366764673
- ALL_PHASE_DU_TOTAL 1367087504
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-37 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2, and briefed-ACTIVE zero dirs release37). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage38` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (push133/status46/release37/assets47/
hangsynth41/stocksess4/statusrc2 + own — present as dir at
snapshot: assets47 (nonzero ACTIVE), release37 (ZERO ACTIVE));
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — now < crossing =
HOLD-not-stale (below), now past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa and phase-pitgate3, not briefed
ACTIVE this lane).

## Delta vs TMPIMAGE37

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (`tmp/phase-hangsynth40` 41601,
`tmp/phase-push133` 3152, `tmp/phase-status46` 8331 gone, see below).
New at census snapshot: `phase-assets47` 2509 (ACTIVE briefed,
nonzero), `phase-release37` 0 (ACTIVE briefed, zero),
`phase-pitgate3` 0 (not briefed, ACTIVE-UNKNOWN).
Gone vs TMPIMAGE37 snapshot: `tmp/phase-hangsynth40` 41601
(was ACTIVE), `phase-push133` 3152 (was ACTIVE-UNKNOWN),
`phase-status46` 8331 (was ACTIVE).
Phase dirs excl. own 28 -> 28 (+0 net: +3 new -3 gone).
Depth≤2 nonzero total 7668224 -> 7617649 (-50575; gone
hangsynth40 41601 + push133 3152 + status46 8331,
new assets47 2509).
Arithmetic: 7617649-7668224=-50575
Arithmetic: 1366764673-1366815248=-50575
Arithmetic: 1367087504-1367138079=-50575
Arithmetic: 28-28=0
Arithmetic: 5-7=-2
Arithmetic: 23-21=2
Arithmetic: 1668659+11997+5816676+117808+2509=7617649
Arithmetic: 929689528+430722241+6232587+117808+2509=1366764673
Arithmetic: 1366764673+322831=1367087504
Arithmetic: 2509-41601-3152-8331=-50575
DU nonzero total 1366815248 -> 1366764673 (-50575). All-phase du
total 1367138079 -> 1367087504 (-50575). Zero count 21 -> 23
(depth≤2; hangsynth40/push133/status46 nonzero gone, assets47
nonzero new, release37/pitgate3 zero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 03:24:13. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 17.040h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 18.544h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 17.044h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 7.691h) |
| tmp/phase-assets47 | 2509 | 2509 | 1 | 2026-12-12T03:23:03+02:00 | 2026-12-12T03:23:03+02:00 | ACTIVE (briefed in-flight) |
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
| tmp/phase-pitgate3 | 0 | 0 | 0 | 2026-12-12T03:24:13+02:00 | 2026-12-12T03:24:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-release37 | 0 | 0 | 0 | 2026-12-12T03:23:14+02:00 | 2026-12-12T03:23:14+02:00 | ZERO (ACTIVE briefed in-flight) |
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
assets47/release37 at snapshot).
Nonzero depth≤2 total 7617649 B; nonzero `du -sb` total
1366764673 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367087504 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (7.691h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00 but newest 21:56:52;
every dir is <24h by both dir and newest measures, none crosses
cutoff 2026-12-11T03:24:13+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE37/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 03:24:13 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical + newest-identical to TMPIMAGE37 tokens
(untouched vs TMPIMAGE37); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 17.040 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 18.544 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 17.044 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T03:24:13+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 17.040h), before
2026-12-12T21:56:52+02:00 (drivers2, 18.544h), and before
2026-12-12T20:26:51+02:00 (pack10, 17.044h). Live depth≤2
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
push133/status46/release37/assets47/hangsynth41/stocksess4/
statusrc2 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
winhostspec 21:20) — re-census then. Prior TMPIMAGE37 hours
17.081/18.586/17.085 at its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage38.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7617649,
NONZERO_TOTAL_BYTES_DU 1366764673, ALL_PHASE_DU_TOTAL 1367087504,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 17.040/18.544/17.044, HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-push133 tmp/phase-status46
tmp/phase-release37 tmp/phase-assets47 tmp/phase-hangsynth41
tmp/phase-stocksess4 tmp/phase-statusrc2 tmp/phase-tmpimage38
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10 tmp/phase-ipa
tmp/phase-tmpimage37 tmp/phase-hangsynth40 tmp/phase-assets47
tmp/phase-release37 tmp/phase-pitgate3
tmp/stockxbl/xbl.elf, delta arithmetic 7617649-7668224=-50575,
1366764673-1366815248=-50575, 1367087504-1367138079=-50575,
28-28=0, 5-7=-2, 23-21=2, 8993738752, 8996335616, 8999919616,
9004142592, 9002307584, 9001795584, 9000046592,
9011712000, 9014657024, 9012002816, REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage38-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage38/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage38-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage38-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage38-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage38-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage38.py`,
`logs/phase-tmpimage38-*.log`.
