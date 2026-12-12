# TMPIMAGE23 audit — `tmp/phase-*` census #23 (REPORT ONLY)

Lane TMPIMAGE23. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs). Scratch only
`tmp/phase-tmpimage23/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage23-*.log`. Harness:
`scripts/test-tmpimage23.py`.

Sources read: `TMPIMAGE22-AUDIT.md` (28 dirs excl. own, 5 nonzero
7618828 B depth≤2 / 1366765852 B du, 23 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio crossings 2026-12-12T20:26:37+02:00
fd10 / 2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00
pack10, 17.613/19.117/17.617h remaining then at its 02:49:51 probe,
conditional 1366644356 B), `TMPIMAGE20-AUDIT.md` (G1..G6 guard
token source), `ASSETS34-AUDIT.md` sibling snapshot-or-absent
(PRESENT at census probe below, scratch ABSENT; carried DF_FREE
8778539008 start / 8777629696 end, TMPIMAGE22 probe 8778788864,
TMPIMAGE21 probe 8778186752, no carried tokens used live), live
`tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage23-census.log` (probe
2026-12-12T02:52:55+02:00, cutoff 2026-12-11T02:52:55+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
hangsynth33 audit ABSENT logs 6 scratch ABSENT;
phoneready2 audit PRESENT 14801 B logs 5 scratch ABSENT;
assets34 audit PRESENT 20302 B logs 8 scratch ABSENT;
status38 audit PRESENT 44125 B logs 5 scratch ABSENT;
push118 audit PRESENT 5826 B logs 8 scratch ABSENT;
health55 audit PRESENT 14382 B logs 18 scratch ABSENT;
release30 audit PRESENT 30400 B logs 0 scratch ABSENT;
tmpimage23 audit ABSENT logs 1 scratch PRESENT;
tmpimage22 audit PRESENT 16864 B logs 6 scratch ABSENT.
ACTIVE_NAMES phase-hangsynth33 phase-phoneready2 phase-assets34
phase-status38 phase-push118 phase-health55 phase-release30
phase-tmpimage23.
None of the 7 briefed-ACTIVE lanes present as `phase-*` dir at
census snapshot (0 of 7 briefed; phoneready2/assets34/status38/
push118/health55/release30 audits landed, scratch cleaned, no dir;
hangsynth33 no dir, no audit). Own `phase-tmpimage23` excluded
from counts.
Churn inside census minutes: `phase-assets35` (mtime
2026-12-12T02:52:50+02:00, 3442 B) and `phase-hangsynth34`
(mtime 2026-12-12T02:51:47+02:00, 16411 B) present at probe,
unbriefed at lane start; briefed-ACTIVE scratch dirs seen in
earlier lane-start listdir (assets34/health55/push118) landed/
cleaned before this probe. Volatile — snapshot only.

Disk dip watch: census-live DF_FREE_LIVE 8766222336 at probe
(census log). TMPIMAGE22 probe token 8778788864 carried above;
ASSETS34 start token 8778539008 carried above; ASSETS34 end token
8777629696 carried above; TMPIMAGE21 probe token 8778186752
carried below in arithmetic.
Arithmetic: 8766222336-8778788864=-12566528
Arithmetic: 8766222336-8778539008=-12316672
Arithmetic: 8766222336-8777629696=-11407360
Arithmetic: 8766222336-8778186752=-11964416
Live free below TMPIMAGE22 probe by 12566528 B and below ASSETS34
start by 12316672 B; DF volatile, no per-lane attribution,
re-measure live before any build.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 27
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 21
- NONZERO_TOTAL_BYTES_DEPTH2 7634993
- NONZERO_TOTAL_BYTES_DU 1366782017
- ALL_PHASE_DU_TOTAL 1367104848
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-22 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (21; incl. `phase-muperfect` du 322831 below
depth2, no briefed-ACTIVE zero dir present at snapshot).
`phase-*.txt` files and other non-dir `tmp/` entries excluded
from phase-* dir counts. Own scratch `phase-tmpimage23`
excluded. Deep = walk entry count below depth≤2 dirs
(indicator only).

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (hangsynth33/phoneready2/assets34/
status38/push118/health55/release30 + own — none present as
phase-* dir at census snapshot; all landed-cleaned or no dir);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table), EXCEPT fd10/drivers2/
pack10 use TMPRECLAIM1/TMPIMAGE22 guard times — now < crossing
= HOLD-not-stale (below), now past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf` (below,
never candidate); ZERO = depth≤2 size 0. All other <24h dirs
are ACTIVE-UNKNOWN, conservatively not candidates this lane.

## Delta vs TMPIMAGE22

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659 du 929689528,
`tmp/phase-drivers2` 11997 du 430722241, `tmp/phase-pack10`
5816676 du 6232587, `tmp/phase-ipa` 117808 du 117808,
`tmp/phase-muperfect` 0 du 322831 — all PRESENT-UNCHANGED.
Gone since TMPIMAGE22 (owner-cleaned/landed): nonzero
`phase-assets34` 3688, zero `phase-status37`, zero
`phase-push117`.
New at census snapshot: nonzero `phase-hangsynth34` 16411
(ACTIVE-UNKNOWN, unbriefed, appeared 02:51:47), nonzero
`phase-assets35` 3442 (ACTIVE-UNKNOWN, unbriefed, appeared
02:52:50 during census).
Phase dirs excl. own 28 -> 27 (-1 net).
Depth≤2 nonzero total 7618828 -> 7634993 (+16165).
Arithmetic: 7634993-7618828=16165
Arithmetic: 16411+3442-3688=16165
Arithmetic: 27-28=-1
Arithmetic: 6-5=1
Arithmetic: 21-23=-2
DU nonzero total 1366765852 -> 1366782017 (+16165). All-phase du
total 1367088683 -> 1367104848 (+16165). Zero count 23 -> 21
(depth≤2; gone zero status37/push117, gone nonzero assets34,
new nonzero hangsynth34/assets35). FD10/drivers2 du >> depth2
from deep trees below depth2. Churn during census minutes is
volatile — snapshot only.
Arithmetic: 1366782017-1366765852=16165
Arithmetic: 1367104848-1367088683=16165
Arithmetic: 1668659+11997+5816676+117808+16411+3442=7634993
Arithmetic: 929689528+430722241+6232587+117808+16411+3442=1366782017
Arithmetic: 1366782017+322831=1367104848

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 02:52:55.

| Dir | du -sb B | Depth≤2 B | Files | Deep | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 27643 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 17.562h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 941 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 19.066h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 5 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 17.565h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 0 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 7.169h) |
| tmp/phase-hangsynth34 | 16411 | 16411 | 1 | 0 | 2026-12-12T02:51:47+02:00 | 2026-12-12T02:51:47+02:00 | ACTIVE-UNKNOWN (<24h, 0.019h, unbriefed) |
| tmp/phase-assets35 | 3442 | 3442 | 1 | 0 | 2026-12-12T02:52:50+02:00 | 2026-12-12T02:52:50+02:00 | ACTIVE-UNKNOWN (<24h, 0.001h, appeared during census) |
| tmp/phase-amssrecover | 0 | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 45 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-preinj | 0 | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 27 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 21 depth≤2, incl. 0 briefed-ACTIVE zero).
Nonzero depth≤2 total 7634993 B; nonzero `du -sb` total
1366782017 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367104848 B). Oldest dir mtime
is phase-drivers2 2026-12-11T19:05:26+02:00 (7.749h old by dir
mtime at earlier probes; 4.934h by newest); every dir is <24h
by both dir and newest measures, none crosses cutoff
2026-12-11T02:52:55+02:00. All `du -sb` rc0, no timeout/partial
(DU_PARTIALS []).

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

Carried from TMPIMAGE22/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 02:52:55 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical + newest-identical to TMPIMAGE22 tokens
(untouched vs TMPIMAGE22); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 17.562 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 19.066 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 17.565 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T02:52:55+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 17.562h), before
2026-12-12T21:56:52+02:00 (drivers2, 19.066h), and before
2026-12-12T20:26:51+02:00 (pack10, 17.565h). Live depth≤2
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
hangsynth33/phoneready2/assets34/status38/push118/health55/
release30 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
winhostspec 21:20) — re-census then.

## Harness / seed / cleanup

`scripts/test-tmpimage23.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 27, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 21 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7634993,
NONZERO_TOTAL_BYTES_DU 1366782017, ALL_PHASE_DU_TOTAL 1367104848,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 17.562/19.066/17.565, HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-hangsynth33 tmp/phase-phoneready2
tmp/phase-assets34 tmp/phase-status38 tmp/phase-push118
tmp/phase-health55 tmp/phase-release30 tmp/phase-tmpimage23
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10 tmp/phase-ipa
tmp/phase-hangsynth34 tmp/phase-assets35
tmp/stockxbl/xbl.elf, delta arithmetic
7634993-7618828=16165, 16411+3442-3688=16165, 27-28=-1, 6-5=1,
21-23=-2, 1366782017-1366765852=16165, 1367104848-1367088683=16165,
8766222336, 8778788864, 8778539008, 8777629696, 8778186752,
REPORT ONLY);
live assert (`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage23-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage23/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage23-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage23-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage23-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage23-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage23.py`,
`logs/phase-tmpimage23-*.log`.
