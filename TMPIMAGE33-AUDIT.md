# TMPIMAGE33 audit — `tmp/phase-*` census #33 (REPORT ONLY)

Lane TMPIMAGE33. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage33/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage33-*.log`. Harness:
`scripts/test-tmpimage33.py`.

Sources read: `TMPIMAGE32-AUDIT.md` (30 dirs excl. own, 8 nonzero
7673591 B depth≤2 / 1366820615 B du, 22 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio fd10 17.262h / drivers2 18.766h /
pack10 17.266h remaining then, crossings 2026-12-12T20:26:37+02:00
fd10 / 2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00
pack10, conditional 1366644356 B), `ASSETS43-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 18167 B, scratch
ABSENT at probe snapshot; carried DF_FREE 9020731392 start /
9020936192 end, TMPIMAGE32 probe 9020645376, TMPIMAGE31 probe
9029259264, ASSETS42 start 9031389184, STATUS42 live 9041825792,
STATUS41 live 9059377152), live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage33-census.log` (probe
2026-12-12T03:12:26+02:00, cutoff 2026-12-11T03:12:26+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
hangsynth39 audit ABSENT logs 1 scratch PRESENT;
release35 audit ABSENT logs 0 scratch ABSENT;
assets43 audit PRESENT 18167 B logs 8 scratch ABSENT;
status44 audit PRESENT 35904 B logs 2 scratch PRESENT;
push129 audit ABSENT logs 0 scratch PRESENT;
guide46 audit PRESENT 4518 B logs 9 scratch ABSENT;
health62 audit ABSENT logs 14 scratch PRESENT;
tmpimage32 audit PRESENT 18312 B logs 6 scratch ABSENT;
tmpimage33 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-assets43 phase-guide46 phase-hangsynth39
phase-health62 phase-push129 phase-release35 phase-status44
phase-tmpimage33.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
4 of 7 briefed excl. own (hangsynth39/health62/push129/status44
present; assets43/release35/guide46 no dir at snapshot; audits
present for assets43/status44/guide46, absent for
hangsynth39/release35/push129/health62, as above).
Own `phase-tmpimage33` excluded from counts.
Churn TMPIMAGE32 probe (03:10:52) -> this probe (03:12:26):
`phase-hangsynth38` 48695 B, `phase-assets43` 2897 B,
`tmp/phase-push128` 219 B, and `tmp/phase-outcome2` 0 B dirs gone
(hangsynth38/outcome2 were briefed ACTIVE at 32; assets43/
push128 were ACTIVE-UNKNOWN successors at 32);
`phase-hangsynth39` 32448 B, `phase-health62` 0 B, and
`phase-push129` 4308 B present at snapshot (briefed ACTIVE
this lane, successors to hangsynth38/push128 lineage);
`phase-status44` 6640 B unchanged size, now briefed ACTIVE.
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 9017929728 at probe
(census log). TMPIMAGE32 probe token 9020645376, ASSETS43 start
token 9020731392 / end token 9020936192, TMPIMAGE31 probe token
9029259264, ASSETS42 start token 9031389184 / end token
9030287360, TMPIMAGE30 probe token 9035304960, ASSETS41 start
token 9031012352 / end token 9033625600, TMPIMAGE29 probe token
9041657856, STATUS42 live token 9041825792, STATUS41 live token
9059377152 carried below in arithmetic.
Arithmetic: 9017929728-9020645376=-2715648
Arithmetic: 9017929728-9020731392=-2801664
Arithmetic: 9017929728-9020936192=-3006464
Arithmetic: 9017929728-9029259264=-11329536
Arithmetic: 9017929728-9031389184=-13459456
Arithmetic: 9017929728-9030287360=-12357632
Arithmetic: 9017929728-9035304960=-17375232
Arithmetic: 9017929728-9031012352=-13082624
Arithmetic: 9017929728-9033625600=-15695872
Arithmetic: 9017929728-9041657856=-23728128
Arithmetic: 9017929728-9041825792=-23896064
Arithmetic: 9017929728-9059377152=-41447424
Live free below TMPIMAGE32 probe by 2715648 B, below ASSETS43
start by 2801664 B, below ASSETS43 end by 3006464 B; DF
volatile, no per-lane attribution, re-measure live before any
build. Notable: 9017929728 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7658536
- NONZERO_TOTAL_BYTES_DU 1366805560
- ALL_PHASE_DU_TOTAL 1367128391
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-32 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2, and briefed-ACTIVE zero dir health62).
`phase-*.txt` files and other non-dir `tmp/` entries excluded
from phase-* dir counts. Own scratch `phase-tmpimage33`
excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (hangsynth39/release35/assets43/
status44/push129/guide46/health62 + own — present as dir at
snapshot: hangsynth39/health62/push129/status44);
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

## Delta vs TMPIMAGE32

Guard trio + `phase-ipa` + `phase-muperfect` + `phase-status44`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831,
`tmp/phase-status44` 6640 du 6640 — all PRESENT-UNCHANGED
(status44 class ACTIVE-UNKNOWN at 32, ACTIVE briefed at 33).
Changed size, same dir: none of the carried nonzero dirs.
New at census snapshot: `phase-hangsynth39` 32448 (ACTIVE
briefed), `phase-health62` 0 (ACTIVE briefed, ZERO),
`phase-push129` 4308 (ACTIVE briefed).
Gone vs TMPIMAGE32 snapshot: `tmp/phase-hangsynth38` 48695
(was ACTIVE), `phase-assets43` 2897 (was ACTIVE-UNKNOWN),
`tmp/phase-push128` 219 (was ACTIVE-UNKNOWN), `tmp/phase-outcome2` 0
(was ACTIVE).
Phase dirs excl. own 30 -> 29 (-1 net: +3 new -4 gone).
Depth≤2 nonzero total 7673591 -> 7658536 (-15055; new
hangsynth39 32448 + push129 4308 = 36756, minus gone
hangsynth38 48695 + assets43 2897 + push128 219 = 51811).
Arithmetic: 7658536-7673591=-15055
Arithmetic: 1366805560-1366820615=-15055
Arithmetic: 1367128391-1367143446=-15055
Arithmetic: 29-30=-1
Arithmetic: 7-8=-1
Arithmetic: 22-22=0
Arithmetic: 32448+4308=36756
Arithmetic: 48695+2897+219=51811
Arithmetic: 36756-51811=-15055
Arithmetic: 1668659+11997+5816676+117808+32448+4308+6640=7658536
Arithmetic: 929689528+430722241+6232587+117808+32448+4308+6640=1366805560
Arithmetic: 1366805560+322831=1367128391
DU nonzero total 1366820615 -> 1366805560 (-15055). All-phase du
total 1367143446 -> 1367128391 (-15055). Zero count 22 -> 22
(depth≤2; outcome2 zero gone, health62 zero new, hangsynth38/
assets43/push128 nonzero gone, hangsynth39/push129 nonzero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 03:12:26. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 17.236h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 18.740h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 17.240h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 7.494h) |
| tmp/phase-hangsynth39 | 32448 | 32448 | 1 | 2026-12-12T03:12:24+02:00 | 2026-12-12T03:12:24+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-push129 | 4308 | 4308 | 2 | 2026-12-12T03:12:19+02:00 | 2026-12-12T03:12:20+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-status44 | 6640 | 6640 | 1 | 2026-12-12T03:10:15+02:00 | 2026-12-12T03:10:15+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health62 | 0 | 0 | 0 | 2026-12-12T03:12:05+02:00 | 2026-12-12T03:12:05+02:00 | ACTIVE (briefed in-flight, ZERO) |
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
hangsynth39/health62/push129/status44 at snapshot).
Nonzero depth≤2 total 7658536 B; nonzero `du -sb` total
1366805560 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367128391 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (7.494h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00 but newest 21:56:52;
every dir is <24h by both dir and newest measures, none crosses
cutoff 2026-12-11T03:12:26+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE32/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 03:12:26 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical + newest-identical to TMPIMAGE32 tokens
(untouched vs TMPIMAGE32); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 17.236 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 18.740 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 17.240 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T03:12:26+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 17.236h), before
2026-12-12T21:56:52+02:00 (drivers2, 18.740h), and before
2026-12-12T20:26:51+02:00 (pack10, 17.240h). Live depth≤2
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
hangsynth39/release35/assets43/status44/push129/guide46/
health62 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
winhostspec 21:20) — re-census then. Prior TMPIMAGE32 hours
17.262/18.766/17.266 at its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage33.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7658536,
NONZERO_TOTAL_BYTES_DU 1366805560, ALL_PHASE_DU_TOTAL 1367128391,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 17.236/18.740/17.240, HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-hangsynth39 tmp/phase-release35
tmp/phase-assets43 tmp/phase-status44 tmp/phase-push129
tmp/phase-guide46 tmp/phase-health62 tmp/phase-tmpimage33
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10 tmp/phase-ipa
tmp/phase-tmpimage32 tmp/stockxbl/xbl.elf, delta arithmetic
7658536-7673591=-15055, 1366805560-1366820615=-15055,
1367128391-1367143446=-15055, 29-30=-1, 7-8=-1, 22-22=0,
9017929728, 9020645376, 9020731392, 9020936192, 9029259264,
9031389184, 9030287360, 9035304960, 9031012352, 9033625600,
9041657856, 9041825792, 9059377152,
REPORT ONLY); live assert (`tmp/stockxbl/xbl.elf` present as
file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage33-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage33/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage33-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage33-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage33-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage33-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage33.py`,
`logs/phase-tmpimage33-*.log`.
