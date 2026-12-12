# TMPIMAGE95 audit — `tmp/phase-*` census #95 (REPORT ONLY)

Lane TMPIMAGE95. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage95/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage95-*.log`. Harness:
`scripts/test-tmpimage95.py`.

Sources read: `TMPIMAGE94-AUDIT.md` (28 dirs, 7 nonzero
7664611 B depth≤2 / 1366811635 B du at its snapshot, 21 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.271h /
drivers2 16.775h / pack10 15.275h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS96-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 17756 B, logs 8,
scratch ABSENT; `ASSETS95-AUDIT.md` PRESENT 16802 B, logs 8,
scratch ABSENT at same probe).
Primary evidence: `logs/phase-tmpimage95-census.log` (probe
2026-12-12T05:11:57+02:00, cutoff 2026-12-11T05:11:57+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status84 audit PRESENT 45781 logs 2 scratch PRESENT;
release78 audit ABSENT logs 1 scratch ABSENT;
hangsynth75 audit ABSENT logs 6 scratch ABSENT;
health107 audit ABSENT logs 15 scratch PRESENT;
assets96 audit PRESENT 17756 logs 8 scratch ABSENT;
stockready13 audit PRESENT 8652 logs 5 scratch ABSENT;
push177 audit PRESENT 4027 logs 2 scratch ABSENT;
tmpimage95 audit ABSENT logs 1 scratch PRESENT;
tmpimage94 audit PRESENT 19882 logs 6 scratch ABSENT;
assets95 audit PRESENT 16802 logs 8 scratch ABSENT;
release77 audit PRESENT 29714 logs 5 scratch ABSENT;
health106 audit PRESENT 15455 logs 19 scratch ABSENT;
phoneready14 audit PRESENT 9286 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status84 phase-release78
phase-hangsynth75 phase-health107 phase-assets96
phase-stockready13 phase-push177 phase-tmpimage95.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
2 of 7 briefed excl. own (status84 5728 ACTIVE briefed;
health107 10506 ACTIVE briefed;
release78 no dir at snapshot (audit ABSENT);
hangsynth75 no dir at snapshot (audit ABSENT);
assets96 no dir at snapshot (audit PRESENT 17756);
stockready13 no dir at snapshot (audit PRESENT 8652);
push177 no dir at snapshot (audit PRESENT 4027)).
Own `phase-tmpimage95` excluded from counts.
Churn TMPIMAGE94 probe (05:10:21) -> this probe (05:11:57):
`phase-assets95` 2915 B dir gone;
`phase-hangsynth75` 40828 B dir gone;
new `phase-health107` 10506 B (ACTIVE briefed).
Churn volatile during census minutes — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8260595712 at probe
(census log). TMPIMAGE94 probe token 8264593408, TMPIMAGE93 probe token 8272564224, TMPIMAGE92 probe token 8273416192, ASSETS96 start token 8269012992, ASSETS96 end token 8262897664, ASSETS95 start token 8267870208, ASSETS95 end token 8267149312 carried here in arithmetic.
Arithmetic: 8260595712-8264593408=-3997696
Arithmetic: 8260595712-8272564224=-11968512
Arithmetic: 8260595712-8273416192=-12820480
Arithmetic: 8260595712-8269012992=-8417280
Arithmetic: 8260595712-8262897664=-2301952
Arithmetic: 8260595712-8267870208=-7274496
Arithmetic: 8260595712-8267149312=-6553600
Live free below TMPIMAGE94 probe by 3997696 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8260595712 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 27
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 21
- NONZERO_TOTAL_BYTES_DEPTH2 7631374
- NONZERO_TOTAL_BYTES_DU 1366778398
- ALL_PHASE_DU_TOTAL 1367101229
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-94 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (21; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage95` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status84/release78/hangsynth75/health107/assets96/stockready13/push177 + own — present as dir at snapshot: status84 5728, health107 10506);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa,
not briefed ACTIVE this lane; assets95/hangsynth75
gone vs TMPIMAGE94, health107 new).

## Delta vs TMPIMAGE94

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE94:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE94 snapshot: `tmp/phase-assets95` 2915,
`tmp/phase-hangsynth75` 40828.
New at census snapshot: `phase-health107` 10506 (ACTIVE briefed).
Phase dirs excl. own 28 -> 27 (-1; -2 gone +1 new = -1).
Depth≤2 nonzero total 7664611 -> 7631374 (-33237; new health107 +10506,
gone assets95/hangsynth75 -43743, net -33237).
Arithmetic: 2915+40828=43743
Arithmetic: 10506-43743=-33237
Arithmetic: 7631374-7664611=-33237
Arithmetic: 1366778398-1366811635=-33237
Arithmetic: 1367101229-1367134466=-33237
Arithmetic: 27-28=-1
Arithmetic: 6-7=-1
Arithmetic: 21-21=0
Arithmetic: 11997+1668659+10506+117808+5816676+5728=7631374
Arithmetic: 430722241+929689528+10506+117808+6232587+5728=1366778398
Arithmetic: 1366778398+322831=1367101229
DU nonzero total 1366811635 -> 1366778398 (-33237). All-phase du
total 1367134466 -> 1367101229 (-33237). Zero count 21 -> 21
(depth≤2; gone nonzero assets95/hangsynth75,
new nonzero health107).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:11:57. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.749h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.244h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health107 | 10506 | 10506 | 2 | 2026-12-12T05:11:12+02:00 | 2026-12-12T05:11:12+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.486h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.248h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status84 | 5728 | 5728 | 1 | 2026-12-12T05:10:18+02:00 | 2026-12-12T05:10:18+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 27 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 21 depth≤2; briefed-ACTIVE dirs present
status84/health107 at snapshot).
Nonzero depth≤2 total 7631374 B; nonzero `du -sb` total
1366778398 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367101229 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.486h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.251h old); touch newest 2026-12-11T19:50:13+02:00 (9.362h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:11:57+02:00. All `du -sb` rc0, no
timeout/partial (DU_PARTIALS [] in census log).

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

Carried from TMPIMAGE94/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:11:57 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE94 tokens
(untouched vs TMPIMAGE94); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.244 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.749 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.248 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:11:57+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.244h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.749h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.248h). Live depth≤2
newest+24h for fd10 is 2026-12-12T20:26:13+02:00 (24s before
guard crossing); drivers2 live depth≤2 newest+24h
(incl. depth2 `.git` dir mtime) 2026-12-12T21:56:52+02:00
equals guard crossing; pack10 live crossing
equals guard crossing. If a future probe is past a crossing
AND du/depth2/dir-mtime/newest unchanged (untouched), that dir
becomes STALE-SPEC with guard sizes above (fd10 929689528,
drivers2 430722241, pack10 6232587, conditional total
1366644356); if touched, re-time from new newest mtime.

Timing spec: re-census AFTER each crossing above before any
deletion decision. At execution all guards must pass or
verdict reverts to HOLD: G1 re-run `du -sb` == token size
(929689528 / 430722241 / 6232587); G2 now ≥ crossing AND
newest mtime unchanged (re-walk depth≤4-ish, TMPRECLAIM1
newest files); G3 recheck audits/logs <1h — stem still
matches no active lane (briefed set then-current, not
status84/release78/hangsynth75/health107/assets96/stockready13/push177/tmpimage95 unless superseded explicitly); G4 path ≠ tmp/stockxbl
and tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.
Token: reclaim-after-crossings+G1..G6

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(ipa 19:42:46, touch 19:50:13, then fd10/pack10 20:26,
checkfix 20:39, winhostspec 21:20, drivers2 guard 21:56) —
re-census then. Prior TMPIMAGE94 hours 15.271/16.775/15.275 at
its probe, TMPIMAGE93 hours 15.298/16.802/15.302, ASSETS96 start
hours 15.258/16.762/15.262 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage95.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 27, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 21 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7631374,
NONZERO_TOTAL_BYTES_DU 1366778398, ALL_PHASE_DU_TOTAL 1367101229,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.244/16.749/15.248,
prior 15.271/16.775/15.275, 15.298/16.802/15.302, 15.258/16.762/15.262,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status84
tmp/phase-release78 tmp/phase-hangsynth75
tmp/phase-health107 tmp/phase-assets96
tmp/phase-stockready13 tmp/phase-push177
tmp/phase-tmpimage95 tmp/phase-tmpimage94
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets95
tmp/stockxbl/xbl.elf,
delta arithmetic 7631374-7664611=-33237,
1366778398-1366811635=-33237, 1367101229-1367134466=-33237,
27-28=-1, 6-7=-1, 21-21=0,
2915+40828=43743, 10506-43743=-33237,
8260595712, 8264593408, 8272564224, 8273416192, 8269012992, 8262897664, 8267870208, 8267149312,
45781, 17756, 16802, 19882, 8652, 4027, 29714, 15455, 9286, 10506, 2915, 40828, 43743, 33237, 5728, 9.486, 9.362, 7.251,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage95-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage95/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage95-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage95-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage95-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage95-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage95.py`,
`logs/phase-tmpimage95-*.log`.
