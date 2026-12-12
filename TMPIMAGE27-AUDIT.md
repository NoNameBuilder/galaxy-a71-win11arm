# TMPIMAGE27 audit — `tmp/phase-*` census #27 (REPORT ONLY)

Lane TMPIMAGE27. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs). Scratch only
`tmp/phase-tmpimage27/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage27-*.log`. Harness:
`scripts/test-tmpimage27.py`.

Sources read: `TMPIMAGE26-AUDIT.md` (28 dirs excl. own, 5 nonzero
7617690 B depth≤2 / 1366764714 B du, 23 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio crossings 2026-12-12T20:26:37+02:00
fd10 / 2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00
pack10, 17.486/18.990/17.490h remaining then at its 02:57:27 probe,
conditional 1366644356 B), `ASSETS37-AUDIT.md` sibling snapshot-or-absent
(PRESENT at census probe below, scratch ABSENT, 16495 B; carried DF_FREE
9059819520 start / 9059614720 end, TMPIMAGE26 probe 9059872768,
TMPIMAGE25 probe 9066418176, ASSETS36 start 9066606592 / end
9066258432, TMPIMAGE24 probe 8759058432, no carried tokens used live
beyond arithmetic below), live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage27-census.log` (probe
2026-12-12T02:58:56+02:00, cutoff 2026-12-11T02:58:56+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
assets37 audit PRESENT 16495 B logs 8 scratch ABSENT;
status41 audit ABSENT logs 1 scratch ABSENT;
health59 audit PRESENT 14602 B logs 15 scratch PRESENT;
hangsynth36 audit ABSENT logs 0 scratch PRESENT;
release32 audit ABSENT logs 0 scratch ABSENT;
push122 audit ABSENT logs 2 scratch PRESENT;
guide45 audit ABSENT logs 0 scratch ABSENT;
tmpimage26 audit PRESENT 16813 B logs 6 scratch ABSENT;
tmpimage27 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-assets37 phase-status41 phase-health59
phase-hangsynth36 phase-release32 phase-push122 phase-guide45
phase-tmpimage27.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
3 of 7 briefed (tmp/phase-health59 zero ACTIVE,
tmp/phase-hangsynth36 nonzero 31776 B ACTIVE,
tmp/phase-push122 nonzero 6157 B ACTIVE);
assets37/status41/release32/guide45 no dir at snapshot
(assets37 audit present as above). Own `phase-tmpimage27` excluded from counts.
Churn between TMPIMAGE26 probe (02:57:27) and this probe (02:58:56):
`phase-assets37`, `phase-hangsynth35`, `phase-push121` gone (owners
cleaned, assets37 audit landed);
`phase-health59`, `phase-hangsynth36`, `phase-push122` appeared by probe
(next-lane dirs, health59/push122 briefed ACTIVE, hangsynth36 briefed ACTIVE).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 9057439744 at probe
(census log). TMPIMAGE26 probe token 9059872768 carried above;
TMPIMAGE25 probe token 9066418176 carried below;
ASSETS37 start token 9059819520 / end token 9059614720 carried below
in arithmetic; ASSETS36 start token 9066606592 / end token 9066258432
carried below; TMPIMAGE24 probe token 8759058432 carried below.
Arithmetic: 9057439744-9059872768=-2433024
Arithmetic: 9057439744-9066418176=-8978432
Arithmetic: 9057439744-9066606592=-9166848
Arithmetic: 9057439744-9066258432=-8818688
Arithmetic: 9057439744-9059819520=-2379776
Arithmetic: 9057439744-9059614720=-2174976
Arithmetic: 9057439744-8759058432=298381312
Live free below TMPIMAGE26 probe by 2433024 B, below TMPIMAGE25 probe
by 8978432 B, below ASSETS37 start by 2379776 B; DF volatile,
no per-lane attribution, re-measure live before any build.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7653073
- NONZERO_TOTAL_BYTES_DU 1366800097
- ALL_PHASE_DU_TOTAL 1367122928
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-26 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2, incl. briefed-ACTIVE zero dir health59).
`phase-*.txt` files and other non-dir `tmp/` entries excluded
from phase-* dir counts. Own scratch `phase-tmpimage27`
excluded. Deep = walk entry count below depth≤2 dirs
(indicator only).

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (assets37/status41/health59/hangsynth36/
release32/push122/guide45 + own — tmp/phase-health59,
tmp/phase-hangsynth36, tmp/phase-push122 present at census snapshot,
others landed/no dir); STALE-CANDIDATE = not active/keeper AND
mtime older than 24h at probe (cutoff above; both dir mtime and
newest depth≤2 mtime checked, exact mtimes in table), EXCEPT
fd10/drivers2/pack10 use TMPRECLAIM1/TMPIMAGE24 guard times —
now < crossing = HOLD-not-stale (below), now past crossing +
untouched would be STALE-SPEC (below); KEEPER =
`tmp/stockxbl/xbl.elf` (below, never candidate); ZERO =
depth≤2 size 0. All other <24h dirs are ACTIVE-UNKNOWN,
conservatively not candidates this lane.

## Delta vs TMPIMAGE26

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659 du 929689528,
`tmp/phase-drivers2` 11997 du 430722241, `tmp/phase-pack10`
5816676 du 6232587, `tmp/phase-ipa` 117808 du 117808,
`tmp/phase-muperfect` 0 du 322831 — all PRESENT-UNCHANGED.
Gone since TMPIMAGE26: `phase-assets37` 0 (was ZERO/ACTIVE-UNKNOWN),
`phase-hangsynth35` 0 (was ACTIVE ZERO), `phase-push121` 2550 (was ACTIVE).
New at census snapshot: `phase-health59` 0 (ACTIVE ZERO),
`phase-hangsynth36` 31776 (ACTIVE), `phase-push122` 6157 (ACTIVE).
Phase dirs excl. own 28 -> 28 (0 net).
Depth≤2 nonzero total 7617690 -> 7653073 (+35383 = +31776 hangsynth36
+6157 push122 -2550 push121).
Arithmetic: 7653073-7617690=35383
Arithmetic: 31776+6157-2550=35383
Arithmetic: 28-28=0
Arithmetic: 6-5=1
Arithmetic: 22-23=-1
Arithmetic: 1366800097-1366764714=35383
DU nonzero total 1366764714 -> 1366800097 (+35383). All-phase du
total 1367087545 -> 1367122928 (+35383). Zero count 23 -> 22
(depth≤2; gone assets37/hangsynth35 zero, new health59 zero,
push121 nonzero gone, hangsynth36/push122 nonzero new, no
other removals).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Arithmetic: 1367122928-1367087545=35383
Arithmetic: 1668659+11997+5816676+117808+31776+6157=7653073
Arithmetic: 929689528+430722241+6232587+117808+31776+6157=1366800097
Arithmetic: 1366800097+322831=1367122928

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 02:58:56.

| Dir | du -sb B | Depth≤2 B | Files | Deep | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 27643 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 17.461h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 941 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 18.965h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 5 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 17.465h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 0 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 7.269h) |
| tmp/phase-hangsynth36 | 31776 | 31776 | 1 | 0 | 2026-12-12T02:58:37+02:00 | 2026-12-12T02:58:46+02:00 | ACTIVE (briefed in-flight, <24h) |
| tmp/phase-push122 | 6157 | 6157 | 9 | 0 | 2026-12-12T02:58:28+02:00 | 2026-12-12T02:58:28+02:00 | ACTIVE (briefed in-flight, <24h) |
| tmp/phase-amssrecover | 0 | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health59 | 0 | 0 | 0 | 0 | 2026-12-12T02:58:01+02:00 | 2026-12-12T02:58:01+02:00 | ACTIVE ZERO (0.015h) |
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

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 depth≤2, incl. 1 briefed-ACTIVE zero
health59; hangsynth36/push122 briefed-ACTIVE nonzero).
Nonzero depth≤2 total 7653073 B; nonzero `du -sb` total
1366800097 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367122928 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (7.269h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00 but newest 21:56:52;
every dir is <24h by both dir and newest measures, none crosses
cutoff 2026-12-11T02:58:56+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE26/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 02:58:56 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical + newest-identical to TMPIMAGE26 tokens
(untouched vs TMPIMAGE26); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 17.461 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 18.965 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 17.465 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T02:58:56+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 17.461h), before
2026-12-12T21:56:52+02:00 (drivers2, 18.965h), and before
2026-12-12T20:26:51+02:00 (pack10, 17.465h). Live depth≤2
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
assets37/status41/health59/hangsynth36/release32/push122/
guide45 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
winhostspec 21:20) — re-census then. Prior TMPIMAGE26 hours
17.486/18.990/17.490 at its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage27.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7653073,
NONZERO_TOTAL_BYTES_DU 1366800097, ALL_PHASE_DU_TOTAL 1367122928,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 17.461/18.965/17.465, HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-assets37 tmp/phase-status41
tmp/phase-health59 tmp/phase-hangsynth36 tmp/phase-release32
tmp/phase-push122 tmp/phase-guide45 tmp/phase-tmpimage27
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10 tmp/phase-ipa
tmp/phase-tmpimage26 tmp/stockxbl/xbl.elf, delta arithmetic
7653073-7617690=35383, 1366800097-1366764714=35383,
1367122928-1367087545=35383, 31776+6157-2550=35383,
28-28=0, 6-5=1, 22-23=-1,
9057439744, 9059872768, 9066418176, 9066606592, 9066258432,
9059819520, 9059614720, 8759058432,
REPORT ONLY);
live assert (`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage27-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage27/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage27-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage27-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage27-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage27-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage27.py`,
`logs/phase-tmpimage27-*.log`.
