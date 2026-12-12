# TMPIMAGE41 audit — `tmp/phase-*` census #41 (REPORT ONLY)

Lane TMPIMAGE41. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage41/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage41-*.log`. Harness:
`scripts/test-tmpimage41.py`.

Sources read: `TMPIMAGE40-AUDIT.md` (29 dirs excl. own, 7 nonzero
7629088 B depth≤2 / 1366776112 B du, 22 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio fd10 16.978h / drivers2 18.482h /
pack10 16.982h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS50-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below, logs 0,
scratch ABSENT at probe snapshot; carried DF_FREE
8994402304 TMPIMAGE40 probe, 8989331456 TMPIMAGE39 probe,
8993738752 TMPIMAGE38 probe, 8990584832 / 8990281728 ASSETS48
start/end, 8996335616 TMPIMAGE37 probe, 8999919616 ASSETS47
start, 9004142592 TMPIMAGE36 probe),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage41-census.log` (probe
2026-12-12T03:30:11+02:00, cutoff 2026-12-11T03:30:11+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
release38 audit PRESENT 34707 B logs 6 scratch ABSENT;
status48 audit ABSENT logs 1 scratch PRESENT;
push137 audit ABSENT logs 0 scratch PRESENT;
assets50 audit ABSENT logs 0 scratch ABSENT;
hangsynth43 audit ABSENT logs 0 scratch ABSENT;
outcomerc1 audit ABSENT logs 1 scratch PRESENT;
health67 audit ABSENT logs 14 scratch PRESENT;
tmpimage41 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-release38 phase-status48 phase-push137
phase-assets50 phase-hangsynth43 phase-outcomerc1
phase-health67 phase-tmpimage41.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
4 of 7 briefed excl. own (status48/push137/outcomerc1 nonzero
ACTIVE, health67 zero ACTIVE; release38/assets50/hangsynth43
no dir at snapshot; audits present for
release38, absent for
status48/push137/assets50/hangsynth43/outcomerc1/health67/
tmpimage41, as above).
Own `phase-tmpimage41` excluded from counts.
Churn TMPIMAGE40 probe (03:27:56) -> this probe (03:30:11):
`phase-assets49` 2863 B, `phase-health66` 0 B,
`phase-release38` 2292 B, `phase-status47` 8793 B dirs gone
(all briefed ACTIVE at 40);
`phase-status48` 7661 B, `phase-push137` 445 B,
`phase-outcomerc1` 1982 B, `phase-health67` 0 B present at
snapshot (all briefed ACTIVE).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8995553280 at probe
(census log). TMPIMAGE40 probe token 8994402304, TMPIMAGE39
probe token 8989331456, TMPIMAGE38
probe token 8993738752, ASSETS48 start token 8990584832 /
end token 8990281728, TMPIMAGE37 probe token 8996335616,
ASSETS47 start token 8999919616, TMPIMAGE36 probe token
9004142592 carried below in arithmetic.
Arithmetic: 8995553280-8994402304=1150976
Arithmetic: 8995553280-8989331456=6221824
Arithmetic: 8995553280-8993738752=1814528
Arithmetic: 8995553280-8990584832=4968448
Arithmetic: 8995553280-8990281728=5271552
Arithmetic: 8995553280-8996335616=-782336
Arithmetic: 8995553280-8999919616=-4366336
Arithmetic: 8995553280-9004142592=-8589312
Live free above TMPIMAGE40 probe by 1150976 B, above
TMPIMAGE39 probe by 6221824 B; DF volatile, no per-lane
attribution, re-measure live before any build. Notable:
8995553280 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7625228
- NONZERO_TOTAL_BYTES_DU 1366772252
- ALL_PHASE_DU_TOTAL 1367095083
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-40 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage41` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (release38/status48/push137/assets50/
hangsynth43/outcomerc1/health67 + own — present as dir at
snapshot: health67 (zero ACTIVE), outcomerc1 (nonzero ACTIVE),
push137 (nonzero ACTIVE), status48 (nonzero ACTIVE));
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

## Delta vs TMPIMAGE40

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (`tmp/phase-assets49` 2863,
`tmp/phase-health66` 0, `tmp/phase-release38` 2292,
`tmp/phase-status47` 8793 gone, see below).
New at census snapshot: `phase-status48` 7661 (ACTIVE briefed,
nonzero), `phase-push137` 445 (ACTIVE briefed, nonzero),
`phase-outcomerc1` 1982 (ACTIVE briefed, nonzero),
`phase-health67` 0 (ACTIVE briefed, zero depth≤2).
Gone vs TMPIMAGE40 snapshot: `tmp/phase-assets49` 2863
(was ACTIVE), `phase-health66` 0 (was ACTIVE),
`phase-release38` 2292 (was ACTIVE),
`phase-status47` 8793 (was ACTIVE).
Phase dirs excl. own 29 -> 29 (+0 net: +4 new -4 gone).
Depth≤2 nonzero total 7629088 -> 7625228 (-3860; gone
assets49 2863 + release38 2292 + status47 8793, new
status48 7661 + push137 445 + outcomerc1 1982).
Arithmetic: 7625228-7629088=-3860
Arithmetic: 1366772252-1366776112=-3860
Arithmetic: 1367095083-1367098943=-3860
Arithmetic: 29-29=0
Arithmetic: 7-7=0
Arithmetic: 22-22=0
Arithmetic: 1668659+11997+5816676+117808+1982+445+7661=7625228
Arithmetic: 929689528+430722241+6232587+117808+1982+445+7661=1366772252
Arithmetic: 1366772252+322831=1367095083
Arithmetic: 1982+445+7661-2863-2292-8793=-3860
DU nonzero total 1366776112 -> 1366772252 (-3860). All-phase du
total 1367098943 -> 1367095083 (-3860). Zero count 22 -> 22
(depth≤2; assets49/release38/status47 nonzero gone, health66
zero gone, status48/push137/outcomerc1 nonzero new, health67
zero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 03:30:11. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.940h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 18.445h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.944h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 7.790h) |
| tmp/phase-health67 | 0 | 0 | 0 | 2026-12-12T03:29:51+02:00 | 2026-12-12T03:29:51+02:00 | ACTIVE (briefed in-flight, ZERO depth≤2) |
| tmp/phase-outcomerc1 | 1982 | 1982 | 1 | 2026-12-12T03:30:02+02:00 | 2026-12-12T03:30:02+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-push137 | 445 | 445 | 1 | 2026-12-12T03:30:04+02:00 | 2026-12-12T03:30:04+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-status48 | 7661 | 7661 | 1 | 2026-12-12T03:28:53+02:00 | 2026-12-12T03:28:53+02:00 | ACTIVE (briefed in-flight) |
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
health67/outcomerc1/push137/status48 at snapshot).
Nonzero depth≤2 total 7625228 B; nonzero `du -sb` total
1366772252 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367095083 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (7.790h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00 but newest 21:56:52;
every dir is <24h by both dir and newest measures, none crosses
cutoff 2026-12-11T03:30:11+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE40/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 03:30:11 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical + newest-identical to TMPIMAGE40 tokens
(untouched vs TMPIMAGE40); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 16.940 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 18.445 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.944 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T03:30:11+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.940h), before
2026-12-12T21:56:52+02:00 (drivers2, 18.445h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.944h). Live depth≤2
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
release38/status48/push137/assets50/hangsynth43/outcomerc1/
health67 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
winhostspec 21:20) — re-census then. Prior TMPIMAGE40 hours
16.978/18.482/16.982 at its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage41.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7625228,
NONZERO_TOTAL_BYTES_DU 1366772252, ALL_PHASE_DU_TOTAL 1367095083,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.940/18.445/16.944, prior 16.978/18.482/16.982,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-release38 tmp/phase-status48
tmp/phase-push137 tmp/phase-assets50 tmp/phase-hangsynth43
tmp/phase-outcomerc1 tmp/phase-health67 tmp/phase-tmpimage41
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10 tmp/phase-ipa
tmp/phase-tmpimage40 tmp/phase-assets49 tmp/phase-health66
tmp/phase-release38 tmp/phase-status47 tmp/stockxbl/xbl.elf,
delta arithmetic 7625228-7629088=-3860,
1366772252-1366776112=-3860, 1367095083-1367098943=-3860,
29-29=0, 7-7=0, 22-22=0, 8995553280, 8994402304, 8989331456,
8993738752, 8990584832, 8990281728, 8996335616, 8999919616,
9004142592, 34707, REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage41-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage41/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage41-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage41-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage41-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage41-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage41.py`,
`logs/phase-tmpimage41-*.log`.
