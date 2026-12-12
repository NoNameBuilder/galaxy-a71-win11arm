# TMPIMAGE29 audit — `tmp/phase-*` census #29 (REPORT ONLY)

Lane TMPIMAGE29. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs). Scratch only
`tmp/phase-tmpimage29/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage29-*.log`. Harness:
`scripts/test-tmpimage29.py`.

Sources read: `TMPIMAGE28-AUDIT.md` (28 dirs excl. own, 4 nonzero
7615140 B depth≤2 / 1366762164 B du, 24 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio crossings 2026-12-12T20:26:37+02:00
fd10 / 2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00
pack10, 17.417/18.921/17.420h remaining then at its 03:01:37 probe,
conditional 1366644356 B), `ASSETS39-AUDIT.md` sibling snapshot-or-absent
(PRESENT at census probe below, scratch ABSENT, 18853 B; carried DF_FREE
9044590592 start / 9044385792 end, TMPIMAGE28 probe 9045127168,
TMPIMAGE27 probe 9057439744, TMPIMAGE26 probe 9059872768,
TMPIMAGE25 probe 9066418176, ASSETS38 start 9055846400 / end 9055375360,
ASSETS37 start 9059819520 / end 9059614720, no carried tokens used live
beyond arithmetic below), live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage29-census.log` (probe
2026-12-12T03:02:51+02:00, cutoff 2026-12-11T03:02:51+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
assets39 audit PRESENT 18853 B logs 8 scratch ABSENT;
status42 audit PRESENT 58520 B logs 0 scratch PRESENT;
hangsynth37 audit ABSENT logs 1 scratch ABSENT;
release33 audit ABSENT logs 2 scratch PRESENT;
push124 audit ABSENT logs 3 scratch ABSENT;
health60 audit PRESENT 15571 B logs 18 scratch ABSENT;
shafix52 audit PRESENT 5937 B logs 8 scratch ABSENT;
shafix53 audit ABSENT logs 9 scratch ABSENT;
bisect3 audit ABSENT logs 1 scratch PRESENT;
tmpimage28 audit PRESENT 17807 B logs 6 scratch ABSENT;
tmpimage29 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-hangsynth37 phase-release33 phase-assets39
phase-push124 phase-status42 phase-health60 phase-shafix52
phase-shafix53 phase-bisect3 phase-tmpimage29.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
3 of 8 briefed excl. own (release33/status42/bisect3 present;
hangsynth37/assets39/push124/health60/shafix52/shafix53 no dir at
snapshot; audits present for assets39/status42/health60/shafix52,
absent for hangsynth37/release33/push124/bisect3/shafix53, as above).
Own `phase-tmpimage29` excluded from counts.
Churn between TMPIMAGE28 probe (03:01:37) and this probe (03:02:51):
`phase-push124`, `phase-shafix52` gone (both were ZERO 0 B);
transient post-28 dirs `phase-assets39` and `phase-shafix53`
appeared and were cleaned before/at probe (owners finished);
`phase-bisect3`, `phase-release33` appeared by probe (briefed
in-flight, classified ACTIVE below).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 9041657856 at probe
(census log). TMPIMAGE28 probe token 9045127168 carried above;
ASSETS39 start token 9044590592 / end token 9044385792 carried above
in arithmetic; TMPIMAGE27 probe token 9057439744 carried below;
TMPIMAGE26 probe token 9059872768 carried below;
TMPIMAGE25 probe token 9066418176 carried below;
ASSETS38 start token 9055846400 / end token 9055375360 carried above
in arithmetic; ASSETS37 start token 9059819520 / end token 9059614720
carried below.
Arithmetic: 9041657856-9045127168=-3469312
Arithmetic: 9041657856-9044590592=-2932736
Arithmetic: 9041657856-9044385792=-2727936
Arithmetic: 9041657856-9057439744=-15781888
Arithmetic: 9041657856-9059872768=-18214912
Arithmetic: 9041657856-9066418176=-24760320
Arithmetic: 9041657856-9055846400=-14188544
Arithmetic: 9041657856-9055375360=-13717504
Arithmetic: 9041657856-9059819520=-18161664
Arithmetic: 9041657856-9059614720=-17956864
Live free below TMPIMAGE28 probe by 3469312 B, below ASSETS39 start
by 2932736 B, below ASSETS39 end by 2727936 B; DF volatile,
no per-lane attribution, re-measure live before any build.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7615140
- NONZERO_TOTAL_BYTES_DU 1366762164
- ALL_PHASE_DU_TOTAL 1367084995
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-28 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2, and briefed-ACTIVE zero dirs bisect3/release33/status42).
`phase-*.txt` files and other non-dir `tmp/` entries excluded
from phase-* dir counts. Own scratch `phase-tmpimage29`
excluded. Deep = walk entry count below depth≤2 dirs
(indicator only).

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (hangsynth37/release33/assets39/push124/
status42/health60/shafix52-class incl. shafix53 successor/bisect3
+ own — present as dir at snapshot: release33/status42/bisect3);
STALE-CANDIDATE = not active/keeper AND
mtime older than 24h at probe (cutoff above; both dir mtime and
newest depth≤2 mtime checked, exact mtimes in table), EXCEPT
fd10/drivers2/pack10 use TMPRECLAIM1/TMPIMAGE24 guard times —
now < crossing = HOLD-not-stale (below), now past crossing +
untouched would be STALE-SPEC (below); KEEPER =
`tmp/stockxbl/xbl.elf` (below, never candidate); ZERO =
depth≤2 size 0. All other <24h dirs are ACTIVE-UNKNOWN,
conservatively not candidates this lane.

## Delta vs TMPIMAGE28

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659 du 929689528,
`tmp/phase-drivers2` 11997 du 430722241, `tmp/phase-pack10`
5816676 du 6232587, `tmp/phase-ipa` 117808 du 117808,
`tmp/phase-muperfect` 0 du 322831 — all PRESENT-UNCHANGED.
Gone since TMPIMAGE28: `phase-push124` 0 (was ZERO/ACTIVE-UNKNOWN),
`phase-shafix52` 0 (was ZERO/ACTIVE-UNKNOWN).
New at census snapshot: `phase-bisect3` 0 (ACTIVE),
`phase-release33` 0 (ACTIVE).
Phase dirs excl. own 28 -> 28 (0 net).
Depth≤2 nonzero total 7615140 -> 7615140 (0; gone/new all zero).
Arithmetic: 7615140-7615140=0
Arithmetic: 1366762164-1366762164=0
Arithmetic: 1367084995-1367084995=0
Arithmetic: 28-28=0
Arithmetic: 4-4=0
Arithmetic: 24-24=0
Arithmetic: 1668659+11997+5816676+117808=7615140
Arithmetic: 929689528+430722241+6232587+117808=1366762164
Arithmetic: 1366762164+322831=1367084995
DU nonzero total 1366762164 -> 1366762164 (0). All-phase du
total 1367084995 -> 1367084995 (0). Zero count 24 -> 24
(depth≤2; gone push124/shafix52 zero, new bisect3/release33 zero,
no other removals). FD10/drivers2 du >> depth2 from deep trees
below depth2. Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 03:02:51.

| Dir | du -sb B | Depth≤2 B | Files | Deep | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 27643 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 17.396h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 941 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 18.900h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 5 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 17.400h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 0 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 7.335h) |
| tmp/phase-amssrecover | 0 | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-bisect3 | 0 | 0 | 0 | 0 | 2026-12-12T03:02:51+02:00 | 2026-12-12T03:02:51+02:00 | ACTIVE (briefed in-flight) |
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
| tmp/phase-release33 | 0 | 0 | 0 | 0 | 2026-12-12T03:02:43+02:00 | 2026-12-12T03:02:43+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status42 | 0 | 0 | 0 | 0 | 2026-12-12T03:01:19+02:00 | 2026-12-12T03:01:19+02:00 | ACTIVE (briefed in-flight; zero depth≤2) |
| tmp/phase-taswin | 0 | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
release33/status42/bisect3 at snapshot).
Nonzero depth≤2 total 7615140 B; nonzero `du -sb` total
1366762164 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367084995 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (7.335h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00 but newest 21:56:52;
every dir is <24h by both dir and newest measures, none crosses
cutoff 2026-12-11T03:02:51+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE28/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 03:02:51 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical + newest-identical to TMPIMAGE28 tokens
(untouched vs TMPIMAGE28); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 17.396 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 18.900 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 17.400 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T03:02:51+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 17.396h), before
2026-12-12T21:56:52+02:00 (drivers2, 18.900h), and before
2026-12-12T20:26:51+02:00 (pack10, 17.400h). Live depth≤2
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
hangsynth37/release33/assets39/push124/status42/health60/
shafix52-class/bisect3 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
winhostspec 21:20) — re-census then. Prior TMPIMAGE28 hours
17.417/18.921/17.420 at its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage29.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7615140,
NONZERO_TOTAL_BYTES_DU 1366762164, ALL_PHASE_DU_TOTAL 1367084995,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 17.396/18.900/17.400, HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-hangsynth37 tmp/phase-release33
tmp/phase-assets39 tmp/phase-push124 tmp/phase-status42
tmp/phase-health60 tmp/phase-shafix52 tmp/phase-shafix53
tmp/phase-bisect3 tmp/phase-tmpimage29 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10 tmp/phase-ipa
tmp/phase-tmpimage28 tmp/stockxbl/xbl.elf, delta arithmetic
7615140-7615140=0, 1366762164-1366762164=0,
1367084995-1367084995=0, 28-28=0, 4-4=0, 24-24=0,
9041657856, 9045127168, 9044590592, 9044385792, 9057439744,
9059872768, 9066418176, 9055846400, 9055375360, 9059819520,
9059614720, REPORT ONLY);
live assert (`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage29-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage29/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage29-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage29-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage29-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage29-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage29.py`,
`logs/phase-tmpimage29-*.log`.
