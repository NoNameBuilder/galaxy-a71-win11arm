# TMPIMAGE32 audit — `tmp/phase-*` census #32 (REPORT ONLY)

Lane TMPIMAGE32. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage32/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage32-*.log`. Harness:
`scripts/test-tmpimage32.py`.

Sources read: `TMPIMAGE31-AUDIT.md` (28 dirs excl. own, 6 nonzero
7666006 B depth≤2 / 1366813030 B du, 22 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio fd10 17.309h / drivers2 18.813h /
pack10 17.313h remaining then, crossings 2026-12-12T20:26:37+02:00
fd10 / 2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00
pack10, conditional 1366644356 B), `ASSETS42-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 17018 B, scratch
ABSENT at probe snapshot; carried DF_FREE 9031389184 start /
9030287360 end, TMPIMAGE31 probe 9029259264, TMPIMAGE30 probe
9035304960, TMPIMAGE29 probe 9041657856, STATUS42 live 9041825792,
STATUS41 live 9059377152), live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage32-census.log` (probe
2026-12-12T03:10:52+02:00, cutoff 2026-12-11T03:10:52+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
assets42 audit PRESENT 17018 B logs 8 scratch ABSENT;
hangsynth38 audit ABSENT logs 2 scratch PRESENT;
release34 audit PRESENT 32832 B logs 1 scratch ABSENT;
push127 audit PRESENT 3592 B logs 4 scratch ABSENT;
status43 audit PRESENT 40773 B logs 5 scratch ABSENT;
outcome2 audit PRESENT 13485 B logs 6 scratch PRESENT;
tmpimage31 audit PRESENT 17574 B logs 6 scratch ABSENT;
tmpimage32 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-hangsynth38 phase-release34 phase-status43
phase-assets42 phase-push127 phase-outcome2 phase-tmpimage32.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
2 of 6 briefed excl. own (hangsynth38/outcome2 present;
release34/status43/assets42/push127 no dir at snapshot; audits
present for release34/status43/assets42/push127/outcome2, absent
for hangsynth38, as above).
Own `phase-tmpimage32` excluded from counts.
Churn TMPIMAGE31 probe (03:08:03) -> this probe (03:10:52):
`phase-assets41`, `phase-status43`, and `phase-push126` dirs
gone (all briefed ACTIVE at 31; audits for assets41/push126
carried from 31, status43 audit PRESENT 40773 B above);
`phase-assets43` 2897 B, `phase-status44` 6640 B,
`phase-push128` 219 B, and `phase-outcome2` 0 B present at
snapshot (successor/new lanes, not in this lane's briefed
ACTIVE set except outcome2 briefed);
`phase-hangsynth38` still 48695 B ACTIVE briefed.
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 9020645376 at probe
(census log). TMPIMAGE31 probe token 9029259264, ASSETS42 start
token 9031389184 / end token 9030287360, TMPIMAGE30 probe token
9035304960, ASSETS41 start token 9031012352 / end token
9033625600, TMPIMAGE29 probe token 9041657856, STATUS42 live
token 9041825792, STATUS41 live token 9059377152 carried below
in arithmetic.
Arithmetic: 9020645376-9029259264=-8613888
Arithmetic: 9020645376-9031389184=-10743808
Arithmetic: 9020645376-9030287360=-9641984
Arithmetic: 9020645376-9035304960=-14659584
Arithmetic: 9020645376-9031012352=-10366976
Arithmetic: 9020645376-9033625600=-12980224
Arithmetic: 9020645376-9041657856=-21012480
Arithmetic: 9020645376-9041825792=-21180416
Arithmetic: 9020645376-9059377152=-38731776
Live free below TMPIMAGE31 probe by 8613888 B, below ASSETS42
start by 10743808 B, below ASSETS42 end by 9641984 B; DF
volatile, no per-lane attribution, re-measure live before any
build. Notable: 9020645376 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 8
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7673591
- NONZERO_TOTAL_BYTES_DU 1366820615
- ALL_PHASE_DU_TOTAL 1367143446
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-31 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2, and briefed-ACTIVE zero dir outcome2).
`phase-*.txt` files and other non-dir `tmp/` entries excluded
from phase-* dir counts. Own scratch `phase-tmpimage32`
excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (hangsynth38/release34/status43/
assets42/push127/outcome2 + own — present as dir at snapshot:
hangsynth38/outcome2); STALE-CANDIDATE = not active/keeper AND
mtime older than 24h at probe (cutoff above; both dir mtime
and newest depth≤2 mtime checked, exact mtimes in table; >24h
rule applied exactly, newest<cutoff = stale), EXCEPT
fd10/drivers2/pack10 use TMPRECLAIM1/TMPIMAGE24 guard times —
now < crossing = HOLD-not-stale (below), now past crossing +
untouched would be STALE-SPEC (below); KEEPER =
`tmp/stockxbl/xbl.elf` (below, never candidate); ZERO =
depth≤2 size 0. All other <24h dirs are ACTIVE-UNKNOWN,
conservatively not candidates this lane (incl. successor dirs
assets43/push128/status44, not briefed ACTIVE this lane).

## Delta vs TMPIMAGE31

Guard trio + `phase-ipa` + `phase-muperfect` + `phase-hangsynth38`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831,
`tmp/phase-hangsynth38` 48695 du 48695 — all PRESENT-UNCHANGED.
Changed size, same dir: none of the carried nonzero dirs.
New at census snapshot: `phase-assets43` 2897 (ACTIVE-UNKNOWN),
`phase-push128` 219 (ACTIVE-UNKNOWN), `phase-status44` 6640
(ACTIVE-UNKNOWN), `phase-outcome2` 0 (ACTIVE briefed, ZERO).
Gone vs TMPIMAGE31 snapshot: `tmp/phase-assets41` 2171 (was ACTIVE),
`phase-status43` 0 (was ACTIVE); `phase-push126` was already
absent at 31 snapshot.
Phase dirs excl. own 28 -> 30 (+2 net: +4 new -2 gone).
Depth≤2 nonzero total 7666006 -> 7673591 (+7585; new
assets43 2897 + push128 219 + status44 6640 = 9756, minus
gone assets41 2171).
Arithmetic: 7673591-7666006=7585
Arithmetic: 1366820615-1366813030=7585
Arithmetic: 1367143446-1367135861=7585
Arithmetic: 30-28=2
Arithmetic: 8-6=2
Arithmetic: 22-22=0
Arithmetic: 2897+219+6640=9756
Arithmetic: 9756-2171=7585
Arithmetic: 1668659+11997+5816676+117808+48695+2897+219+6640=7673591
Arithmetic: 929689528+430722241+6232587+117808+48695+2897+219+6640=1366820615
Arithmetic: 1366820615+322831=1367143446
DU nonzero total 1366813030 -> 1366820615 (+7585). All-phase du
total 1367135861 -> 1367143446 (+7585). Zero count 22 -> 22
(depth≤2; outcome2 zero new, status43 zero gone, assets41
nonzero gone, three successor nonzero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 03:10:52. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 17.262h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 18.766h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 17.266h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 7.468h) |
| tmp/phase-hangsynth38 | 48695 | 48695 | 2 | 2026-12-12T03:08:03+02:00 | 2026-12-12T03:08:03+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-assets43 | 2897 | 2897 | 1 | 2026-12-12T03:10:50+02:00 | 2026-12-12T03:10:50+02:00 | ACTIVE-UNKNOWN (<24h, successor snapshot) |
| tmp/phase-push128 | 219 | 219 | 1 | 2026-12-12T03:10:01+02:00 | 2026-12-12T03:10:01+02:00 | ACTIVE-UNKNOWN (<24h, successor snapshot) |
| tmp/phase-status44 | 6640 | 6640 | 1 | 2026-12-12T03:10:15+02:00 | 2026-12-12T03:10:15+02:00 | ACTIVE-UNKNOWN (<24h, successor snapshot) |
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
| tmp/phase-outcome2 | 0 | 0 | 0 | 2026-12-12T03:10:51+02:00 | 2026-12-12T03:10:51+02:00 | ACTIVE (briefed in-flight, ZERO) |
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

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
hangsynth38/outcome2 at snapshot).
Nonzero depth≤2 total 7673591 B; nonzero `du -sb` total
1366820615 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367143446 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (7.468h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00 but newest 21:56:52;
every dir is <24h by both dir and newest measures, none crosses
cutoff 2026-12-11T03:10:52+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE31/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 03:10:52 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical + newest-identical to TMPIMAGE31 tokens
(untouched vs TMPIMAGE31); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 17.262 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 18.766 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 17.266 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T03:10:52+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 17.262h), before
2026-12-12T21:56:52+02:00 (drivers2, 18.766h), and before
2026-12-12T20:26:51+02:00 (pack10, 17.266h). Live depth≤2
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
hangsynth38/release34/status43/assets42/push127/outcome2
unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
winhostspec 21:20) — re-census then. Prior TMPIMAGE31 hours
17.309/18.813/17.313 at its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage32.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7673591,
NONZERO_TOTAL_BYTES_DU 1366820615, ALL_PHASE_DU_TOTAL 1367143446,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 17.262/18.766/17.266, HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-hangsynth38 tmp/phase-release34
tmp/phase-status43 tmp/phase-assets42 tmp/phase-push127
tmp/phase-outcome2 tmp/phase-tmpimage32 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10 tmp/phase-ipa
tmp/phase-tmpimage31 tmp/stockxbl/xbl.elf, delta arithmetic
7673591-7666006=7585, 1366820615-1366813030=7585,
1367143446-1367135861=7585, 30-28=2, 8-6=2, 22-22=0,
9020645376, 9029259264, 9031389184, 9030287360, 9035304960,
9031012352, 9033625600, 9041657856, 9041825792, 9059377152,
REPORT ONLY); live assert (`tmp/stockxbl/xbl.elf` present as
file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage32-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage32/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage32-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage32-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage32-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage32-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage32.py`,
`logs/phase-tmpimage32-*.log`.
