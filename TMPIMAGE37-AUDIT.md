# TMPIMAGE37 audit — `tmp/phase-*` census #37 (REPORT ONLY)

Lane TMPIMAGE37. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage37/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage37-*.log`. Harness:
`scripts/test-tmpimage37.py`.

Sources read: `TMPIMAGE36-AUDIT.md` (28 dirs excl. own, 5 nonzero
7620328 B depth≤2 / 1366767352 B du, 23 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio fd10 17.115h / drivers2 18.619h /
pack10 17.119h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS46-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 16418 B,
logs 8, scratch ABSENT at probe snapshot; carried DF_FREE
9002307584 ASSETS46 start / 9001795584 ASSETS46 end,
9004142592 TMPIMAGE36 probe, 9011712000 TMPIMAGE35 probe,
9014657024 TMPIMAGE34 probe, 9012002816 STATUS45 live),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage37-census.log` (probe
2026-12-12T03:21:44+02:00, cutoff 2026-12-11T03:21:44+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
hangsynth40 audit ABSENT logs 2 scratch PRESENT;
release36 audit PRESENT 35236 B logs 5 scratch ABSENT;
assets46 audit PRESENT 16418 B logs 8 scratch ABSENT;
push132 audit PRESENT 3724 B logs 4 scratch ABSENT;
status46 audit ABSENT logs 1 scratch PRESENT;
stockready2 audit PRESENT 5881 B logs 4 scratch ABSENT;
shafix54 audit PRESENT 4785 B logs 8 scratch ABSENT;
tmpimage36 audit PRESENT 17553 B logs 6 scratch ABSENT;
tmpimage37 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-assets46 phase-hangsynth40 phase-push132
phase-release36 phase-shafix54 phase-status46 phase-stockready2
phase-tmpimage37.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
2 of 7 briefed excl. own (hangsynth40/status46 present;
release36/assets46/push132/stockready2/shafix54 no dir at snapshot;
audits present for release36/assets46/push132/stockready2/shafix54,
absent for hangsynth40/status46, as above).
Own `phase-tmpimage37` excluded from counts.
Churn TMPIMAGE36 probe (03:19:44) -> this probe (03:21:44):
`phase-release36` 5188 B, `phase-health64` 0 B dirs gone
(release36 was ACTIVE nonzero, health64 ZERO ACTIVE at 36);
`phase-status46` 8331 B, `phase-push133` 3152 B present at
snapshot (status46 briefed ACTIVE; push133 not briefed,
ACTIVE-UNKNOWN), `phase-hangsynth40` 0 -> 41601 B.
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8996335616 at probe
(census log). TMPIMAGE36 probe token 9004142592, ASSETS46
start token 9002307584 / end token 9001795584, TMPIMAGE35
probe token 9011712000, TMPIMAGE34 probe token 9014657024,
STATUS45 live token 9012002816, ASSETS44 start token
9015201792 / end token 9014599680, ASSETS45 start token
9004843008 / end token 9005064192 carried below in arithmetic.
Arithmetic: 8996335616-9004142592=-7806976
Arithmetic: 8996335616-9002307584=-5971968
Arithmetic: 8996335616-9001795584=-5459968
Arithmetic: 8996335616-9011712000=-15376384
Arithmetic: 8996335616-9014657024=-18321408
Arithmetic: 8996335616-9012002816=-15667200
Arithmetic: 8996335616-9015201792=-18866176
Arithmetic: 8996335616-9014599680=-18264064
Arithmetic: 8996335616-9004843008=-8507392
Arithmetic: 8996335616-9005064192=-8728576
Live free below TMPIMAGE36 probe by 7806976 B, below ASSETS46
start by 5971968 B, below ASSETS46 end by 5459968 B; DF
volatile, no per-lane attribution, re-measure live before any
build. Notable: 8996335616 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 21
- NONZERO_TOTAL_BYTES_DEPTH2 7668224
- NONZERO_TOTAL_BYTES_DU 1366815248
- ALL_PHASE_DU_TOTAL 1367138079
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-36 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (21; incl. `phase-muperfect` du 322831 below
depth2, and briefed-ACTIVE zero dirs none this lane —
hangsynth40/status46 nonzero). `phase-*.txt` files and other
non-dir `tmp/` entries excluded from phase-* dir counts. Own
scratch `phase-tmpimage37` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (hangsynth40/release36/assets46/
push132/status46/stockready2/shafix54 + own — present as dir at
snapshot: hangsynth40/status46 (nonzero ACTIVE));
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — now < crossing =
HOLD-not-stale (below), now past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa and phase-push133, not briefed
ACTIVE this lane).

## Delta vs TMPIMAGE36

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (`tmp/phase-release36` 5188 and
`tmp/phase-health64` 0 gone, see below).
New at census snapshot: `phase-status46` 8331 (ACTIVE briefed,
nonzero), `phase-push133` 3152 (not briefed, ACTIVE-UNKNOWN),
`phase-hangsynth40` 41601 (ACTIVE briefed, was 0 at 36).
Gone vs TMPIMAGE36 snapshot: `tmp/phase-release36` 5188
(was ACTIVE), `phase-health64` 0 (was ZERO ACTIVE briefed at 36).
Phase dirs excl. own 28 -> 28 (+0 net: +2 new -2 gone).
Depth≤2 nonzero total 7620328 -> 7668224 (+47896; gone
release36 5188, new/grown hangsynth40 41601 + push133 3152 +
status46 8331).
Arithmetic: 7668224-7620328=47896
Arithmetic: 1366815248-1366767352=47896
Arithmetic: 1367138079-1367090183=47896
Arithmetic: 28-28=0
Arithmetic: 7-5=2
Arithmetic: 21-23=-2
Arithmetic: 1668659+11997+5816676+117808+41601+3152+8331=7668224
Arithmetic: 929689528+430722241+6232587+117808+41601+3152+8331=1366815248
Arithmetic: 1366815248+322831=1367138079
Arithmetic: 41601+3152+8331-5188=47896
DU nonzero total 1366767352 -> 1366815248 (+47896). All-phase du
total 1367090183 -> 1367138079 (+47896). Zero count 23 -> 21
(depth≤2; health64 zero gone, hangsynth40 zero->nonzero,
release36 nonzero gone, push133/status46 nonzero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 03:21:44. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 17.081h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 18.586h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 17.085h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 7.649h) |
| tmp/phase-hangsynth40 | 41601 | 41601 | 6 | 2026-12-12T03:21:01+02:00 | 2026-12-12T03:21:01+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-push133 | 3152 | 3152 | 1 | 2026-12-12T03:21:44+02:00 | 2026-12-12T03:21:44+02:00 | ACTIVE-UNKNOWN (<24h, 0.000h) |
| tmp/phase-status46 | 8331 | 8331 | 1 | 2026-12-12T03:21:07+02:00 | 2026-12-12T03:21:07+02:00 | ACTIVE (briefed in-flight) |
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

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 21 depth≤2; briefed-ACTIVE dirs present
hangsynth40/status46 at snapshot).
Nonzero depth≤2 total 7668224 B; nonzero `du -sb` total
1366815248 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367138079 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (7.649h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00 but newest 21:56:52;
every dir is <24h by both dir and newest measures, none crosses
cutoff 2026-12-11T03:21:44+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE36/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 03:21:44 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical + newest-identical to TMPIMAGE36 tokens
(untouched vs TMPIMAGE36); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 17.081 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 18.586 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 17.085 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T03:21:44+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 17.081h), before
2026-12-12T21:56:52+02:00 (drivers2, 18.586h), and before
2026-12-12T20:26:51+02:00 (pack10, 17.085h). Live depth≤2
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
hangsynth40/release36/assets46/push132/status46/stockready2/
shafix54 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
winhostspec 21:20) — re-census then. Prior TMPIMAGE36 hours
17.115/18.619/17.119 at its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage37.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 21 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7668224,
NONZERO_TOTAL_BYTES_DU 1366815248, ALL_PHASE_DU_TOTAL 1367138079,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 17.081/18.586/17.085, HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-hangsynth40 tmp/phase-release36
tmp/phase-assets46 tmp/phase-push132 tmp/phase-status46
tmp/phase-stockready2 tmp/phase-shafix54 tmp/phase-tmpimage37
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10 tmp/phase-ipa
tmp/phase-tmpimage36 tmp/phase-health64 tmp/phase-push133
tmp/stockxbl/xbl.elf, delta arithmetic 7668224-7620328=47896,
1366815248-1366767352=47896, 1367138079-1367090183=47896,
28-28=0, 7-5=2, 21-23=-2, 8996335616, 9004142592, 9002307584,
9001795584, 9011712000, 9014657024, 9012002816, 9015201792,
9014599680, 9004843008, 9005064192, REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage37-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage37/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage37-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage37-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage37-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage37-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage37.py`,
`logs/phase-tmpimage37-*.log`.
