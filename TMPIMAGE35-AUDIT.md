# TMPIMAGE35 audit — `tmp/phase-*` census #35 (REPORT ONLY)

Lane TMPIMAGE35. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage35/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage35-*.log`. Harness:
`scripts/test-tmpimage35.py`.

Sources read: `TMPIMAGE34-AUDIT.md` (28 dirs excl. own, 6 nonzero
7626648 B depth≤2 / 1366773672 B du, 22 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio fd10 17.207h / drivers2 18.712h /
pack10 17.211h remaining then, crossings 2026-12-12T20:26:37+02:00
fd10 / 2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00
pack10, conditional 1366644356 B), `ASSETS45-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below, logs 0, scratch
ABSENT at probe snapshot; carried DF_FREE 9014657024 TMPIMAGE34
probe, 9015201792 ASSETS44 start / 9014599680 ASSETS44 end,
9017929728 TMPIMAGE33 probe, 9020645376 TMPIMAGE32 probe,
9029259264 TMPIMAGE31 probe, 9020731392 ASSETS43 start,
9022808064 STATUS44 live), live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage35-census.log` (probe
2026-12-12T03:17:46+02:00, cutoff 2026-12-11T03:17:46+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
hangsynth40 audit ABSENT logs 0 scratch ABSENT;
release35 audit PRESENT 36701 B logs 5 scratch ABSENT;
status45 audit PRESENT 39467 B logs 1 scratch PRESENT;
push130 audit PRESENT 3963 B logs 4 scratch ABSENT;
assets45 audit ABSENT logs 0 scratch ABSENT;
photorec3 audit ABSENT logs 1 scratch PRESENT;
health63 audit PRESENT 14237 B logs 18 scratch ABSENT;
tmpimage34 audit PRESENT 18442 B logs 6 scratch ABSENT;
tmpimage35 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-assets45 phase-hangsynth40 phase-health63
phase-photorec3 phase-push130 phase-release35 phase-status45
phase-tmpimage35.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
2 of 7 briefed excl. own (status45/photorec3 present;
release35/push130/assets45/hangsynth40/health63 no dir at
snapshot; audits present for release35/status45/push130/
health63, absent for hangsynth40/assets45/photorec3, as above).
Own `phase-tmpimage35` excluded from counts.
Churn TMPIMAGE34 probe (03:14:10) -> this probe (03:17:46):
`phase-release35` 4460 B, `phase-health63` 0 B dirs gone
(release35 briefed ACTIVE at 34, health63 ACTIVE-UNKNOWN at 34);
`phase-photorec3` 0 B present at snapshot (briefed ACTIVE
this lane). Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 9011712000 at probe
(census log). TMPIMAGE34 probe token 9014657024, ASSETS44 start
token 9015201792 / end token 9014599680, TMPIMAGE33 probe token
9017929728, TMPIMAGE32 probe token 9020645376, TMPIMAGE31 probe
token 9029259264, ASSETS43 start token 9020731392 / end token
9020936192, STATUS44 live token 9022808064 / end token
9022689280, TMPIMAGE30 probe token 9035304960, TMPIMAGE29 probe
token 9041657856, STATUS42 live token 9041825792, STATUS41 live
token 9059377152, ASSETS42 start token 9031389184 carried below
in arithmetic.
Arithmetic: 9011712000-9014657024=-2945024
Arithmetic: 9011712000-9015201792=-3489792
Arithmetic: 9011712000-9014599680=-2887680
Arithmetic: 9011712000-9017929728=-6217728
Arithmetic: 9011712000-9020645376=-8933376
Arithmetic: 9011712000-9029259264=-17547264
Arithmetic: 9011712000-9020731392=-9019392
Arithmetic: 9011712000-9020936192=-9224192
Arithmetic: 9011712000-9022808064=-11096064
Arithmetic: 9011712000-9022689280=-10977280
Arithmetic: 9011712000-9035304960=-23592960
Arithmetic: 9011712000-9041657856=-29945856
Arithmetic: 9011712000-9041825792=-30113792
Arithmetic: 9011712000-9059377152=-47665152
Arithmetic: 9011712000-9031389184=-19677184
Live free below TMPIMAGE34 probe by 2945024 B, below ASSETS44
start by 3489792 B, below ASSETS44 end by 2887680 B; DF
volatile, no per-lane attribution, re-measure live before any
build. Notable: 9011712000 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 27
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7622188
- NONZERO_TOTAL_BYTES_DU 1366769212
- ALL_PHASE_DU_TOTAL 1367092043
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-34 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2, and briefed-ACTIVE zero dir photorec3).
`phase-*.txt` files and other non-dir `tmp/` entries excluded
from phase-* dir counts. Own scratch `phase-tmpimage35`
excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (release35/status45/push130/assets45/
hangsynth40/photorec3/health63 + own — present as dir at
snapshot: status45 (nonzero ACTIVE), photorec3 (zero));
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

## Delta vs TMPIMAGE34

Guard trio + `phase-ipa` + `phase-muperfect` + `phase-status45`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831,
`tmp/phase-status45` 7048 du 7048 — all PRESENT-UNCHANGED.
Changed size, same dir: none of the carried nonzero dirs.
New at census snapshot: `phase-photorec3` 0 (ACTIVE briefed,
ZERO).
Gone vs TMPIMAGE34 snapshot: `tmp/phase-release35` 4460
(was ACTIVE), `phase-health63` 0 (was ACTIVE-UNKNOWN ZERO).
Phase dirs excl. own 28 -> 27 (-1 net: +1 new -2 gone).
Depth≤2 nonzero total 7626648 -> 7622188 (-4460; gone
release35 4460, new photorec3 0).
Arithmetic: 7622188-7626648=-4460
Arithmetic: 1366769212-1366773672=-4460
Arithmetic: 1367092043-1367096503=-4460
Arithmetic: 27-28=-1
Arithmetic: 5-6=-1
Arithmetic: 22-22=0
Arithmetic: 1668659+11997+5816676+117808+7048=7622188
Arithmetic: 929689528+430722241+6232587+117808+7048=1366769212
Arithmetic: 1366769212+322831=1367092043
DU nonzero total 1366773672 -> 1366769212 (-4460). All-phase du
total 1367096503 -> 1367092043 (-4460). Zero count 22 -> 22
(depth≤2; health63 zero gone, photorec3 zero new, release35
nonzero gone).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 03:17:46. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 17.148h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 18.652h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 17.151h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 7.583h) |
| tmp/phase-status45 | 7048 | 7048 | 1 | 2026-12-12T03:14:05+02:00 | 2026-12-12T03:14:05+02:00 | ACTIVE (briefed in-flight) |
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
| tmp/phase-photorec3 | 0 | 0 | 0 | 2026-12-12T03:16:17+02:00 | 2026-12-12T03:16:17+02:00 | ZERO (ACTIVE briefed in-flight) |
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

Totals: PHASE_DIRS_EXCL_OWN 27 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
status45/photorec3 at snapshot).
Nonzero depth≤2 total 7622188 B; nonzero `du -sb` total
1366769212 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367092043 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (7.583h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00 but newest 21:56:52;
every dir is <24h by both dir and newest measures, none crosses
cutoff 2026-12-11T03:17:46+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE34/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 03:17:46 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical + newest-identical to TMPIMAGE34 tokens
(untouched vs TMPIMAGE34); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 17.148 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 18.652 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 17.151 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T03:17:46+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 17.148h), before
2026-12-12T21:56:52+02:00 (drivers2, 18.652h), and before
2026-12-12T20:26:51+02:00 (pack10, 17.151h). Live depth≤2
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
release35/status45/push130/assets45/hangsynth40/photorec3/
health63 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
winhostspec 21:20) — re-census then. Prior TMPIMAGE34 hours
17.207/18.712/17.211 at its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage35.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 27, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7622188,
NONZERO_TOTAL_BYTES_DU 1366769212, ALL_PHASE_DU_TOTAL 1367092043,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 17.148/18.652/17.151, HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-release35 tmp/phase-status45
tmp/phase-push130 tmp/phase-assets45 tmp/phase-hangsynth40
tmp/phase-photorec3 tmp/phase-health63 tmp/phase-tmpimage35
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10 tmp/phase-ipa
tmp/phase-tmpimage34 tmp/stockxbl/xbl.elf, delta arithmetic
7622188-7626648=-4460, 1366769212-1366773672=-4460,
1367092043-1367096503=-4460, 27-28=-1, 5-6=-1, 22-22=0,
9011712000, 9014657024, 9015201792, 9014599680, 9017929728,
9020645376, 9029259264, 9020731392, 9020936192, 9022808064,
9022689280, 9035304960, 9041657856, 9041825792, 9059377152,
9031389184, REPORT ONLY); live assert (`tmp/stockxbl/xbl.elf`
present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage35-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage35/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage35-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage35-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage35-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage35-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage35.py`,
`logs/phase-tmpimage35-*.log`.
