# TMPIMAGE286 audit — `tmp/phase-*` census #286 (REPORT ONLY)
Lane TMPIMAGE286. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage286/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage286-*.log`.
Harness: `scripts/test-tmpimage286.py`.
Sources read: `TMPIMAGE285-AUDIT.md` (30 dirs excl. own scan, 6 nonzero
7619498 B depth≤2 / 1366766522 B du, 24 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.932h /
drivers2 9.436h / pack10 7.936h remaining then at
2026-12-12T12:30:43+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6519803904 at TMPIMAGE285),
`ASSETS273-AUDIT.md` sibling snapshot-or-absent ABSENT at probe below (logs 0, scratch False).
Primary evidence: `logs/phase-tmpimage286-census.log` (probe
2026-12-12T12:32:35+02:00, cutoff 2026-12-11T12:32:35+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status207 audit PRESENT 57594 logs 5 scratch False;
release248 audit PRESENT 30271 logs 6 scratch False;
hangsynth194 audit ABSENT logs 0 scratch True;
health264 audit ABSENT logs 2 scratch True;
assets273 audit ABSENT logs 0 scratch False;
stocksess53 audit PRESENT 17516 logs 6 scratch False;
push306 audit ABSENT logs 0 scratch False;
tmpimage286 audit ABSENT logs 1 scratch True (own census log at probe).
ACTIVE_NAMES phase-status207 phase-release248 phase-hangsynth194 phase-health264 phase-assets273 phase-stocksess53 phase-push306 phase-tmpimage286.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
2 of 7 briefed slots excl. own (phase-hangsynth194, phase-health264 present; phase-status207, phase-release248, phase-assets273, phase-stocksess53, phase-push306 no dir at snapshot).
Own `phase-tmpimage286` excluded from counts.
Churn TMPIMAGE285 probe (2026-12-12T12:30:43+02:00) -> this probe scan (2026-12-12T12:32:35+02:00):
`phase-hangsynth194`, `phase-health264` dirs new at census snapshot scan vs TMPIMAGE285 census scan;
`phase-assets272`, `phase-health263`, `phase-status207`, `phase-stocksess53` dirs gone vs TMPIMAGE285 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS273 audit ABSENT at probe (logs 0, scratch False); sibling snapshot recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 28 -> 28 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6501605376 at probe
(census log). TMPIMAGE285 probe token 6519803904.
DF_FREE_END 6501507072 at census end (churn during census).
Arithmetic: 7667692-7619498=48194
Arithmetic: 1366814716-1366766522=48194
Arithmetic: 1367137547-1367089353=48194
Arithmetic: 28-30=-2
Arithmetic: 5-6=-1
Arithmetic: 23-24=-1
Arithmetic: 52552-2993-1365=48194
Arithmetic: 1668659+11997+5816676+117808+52552=7667692
Arithmetic: 929689528+430722241+6232587+117808+52552=1366814716
Arithmetic: 1366814716+322831=1367137547
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+52552=1366814716
Arithmetic: 6501605376-6519803904=-18198528
Arithmetic: 6501507072-6501605376=-98304
Arithmetic: 6501507072-6519803904=-18296832
Arithmetic: 7.932-7.900=0.032
Arithmetic: 9.436-9.404=0.032
Arithmetic: 7.936-7.904=0.032
Live free vs TMPIMAGE285 probe by -18198528 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6501605376 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7667692
- NONZERO_TOTAL_BYTES_DU 1366814716
- ALL_PHASE_DU_TOTAL 1367137547
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6501605376
- DF_FREE_END 6501507072

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-285 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage286` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status207/release248/hangsynth194/health264/assets273/stocksess53/push306 + own — tmp/phase-status207 tmp/phase-release248 tmp/phase-hangsynth194 tmp/phase-health264 tmp/phase-assets273 tmp/phase-stocksess53 tmp/phase-push306 tmp/phase-tmpimage286 — 2 of 7 briefed present at snapshot scan: hangsynth194, health264);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa).

## Delta vs TMPIMAGE285

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE285:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-hangsynth194` (52552 nonzero, ACTIVE briefed), `phase-health264` (0 zero, ACTIVE briefed). Gone vs TMPIMAGE285 census scan: `phase-assets272` (2993), `phase-health263` (0), `phase-status207` (0), `phase-stocksess53` (1365). Changed among survivors: none noted (guard trio/ipa/muperfect exact; other survivors zero unchanged).
Phase dirs excl. own 30 -> 28 (-2; +2 new (hangsynth194, health264) -4 gone (assets272, health263, status207, stocksess53) = -2; scan snapshot 28, census end 28).
Depth≤2 nonzero total 7619498 -> 7667692 (+48194; hangsynth194 0 -> 52552 new, assets272 2993 -> gone, stocksess53 1365 -> gone, new nonzero +1 dir, gone nonzero -2 dir, net nonzero -1 (6 -> 5), net zero -1 (24 -> 23), guard/ipa/muperfect delta 0, net +48194).
DU nonzero total 1366766522 -> 1366814716 (+48194). All-phase du
total 1367089353 -> 1367137547 (+48194). Zero count 24 -> 23
(depth≤2; gone zero health263/status207 -2 zero, new zero health264 +1 zero, new nonzero hangsynth194 no zero effect, gone nonzero assets272/stocksess53 -2 nonzero no zero effect, net -1; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS273 audit ABSENT at probe (logs 0, scratch False at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE285 audit PRESENT (see prior census). Status207 PRESENT at probe (57594, logs 5, scratch False); release248 PRESENT at probe (30271, logs 6, scratch False); hangsynth194 ABSENT at probe (logs 0, scratch True); health264 ABSENT at probe (logs 2, scratch True); assets273 ABSENT at probe (logs 0, scratch False); stocksess53 PRESENT at probe (17516, logs 6, scratch False); push306 ABSENT at probe (logs 0, scratch False). Endprobe churn 0 (28 -> 28).
Briefed-ACTIVE absent dirs at scan: tmp/phase-status207, tmp/phase-release248, tmp/phase-assets273, tmp/phase-stocksess53, tmp/phase-push306 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-hangsynth194, tmp/phase-health264.
Guard trio fd10/drivers2/pack10 remaining then 7.932/9.436/7.936 at TMPIMAGE285 probe -> now 7.900/9.404/7.904 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:32:35+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.275h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.343h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.644h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.892h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.580h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.404h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.900h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.550h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.550h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.549h) |
| tmp/phase-hangsynth194 | 52552 | 52552 | 1 | 2026-12-12T12:31:45+02:00 | 2026-12-12T12:32:20+02:00 | ACTIVE briefed (<24h, 0.004h) |
| tmp/phase-health264 | 0 | 0 | 0 | 2026-12-12T12:31:58+02:00 | 2026-12-12T12:31:58+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.010h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.549h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 16.830h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.543h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.544h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.542h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.904h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.196h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.094h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.494h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.494h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.494h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.493h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.706h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.094h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.194h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.504h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status207, tmp/phase-release248, tmp/phase-assets273, tmp/phase-stocksess53, tmp/phase-push306 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-hangsynth194, tmp/phase-health264.
Endprobe churn: scan 28 -> census end 28 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS273 sibling audit ABSENT at probe (logs 0, scratch False at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
2 of 7 briefed slots excl. own at snapshot scan; census end 28 excl. own).
Nonzero depth≤2 total 7667692 B; nonzero `du -sb` total
1366814716 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367137547 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.453h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (16.830h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.595h old); touch newest 2026-12-11T19:50:13+02:00 (16.706h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:32:35+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE285/TMPIMAGE284/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:32:35+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE285 tokens
(untouched vs TMPIMAGE285); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.900 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.404 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.904 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:32:35+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.900h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 9.404h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 7.904h remaining). Live depth≤2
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
status207/release248/hangsynth194/health264/assets273/stocksess53/push306/tmpimage286 unless superseded explicitly); G4 path ≠ tmp/stockxbl
and tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.
Token: reclaim-after-crossings+G1..G6

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(ipa 19:42:46, touch 19:50:13, then fd10 guard 20:26:37,
pack10 guard 20:26:51, checkfix 20:39:06, winhostspec 21:20:57, drivers2 guard 21:56:52) —
re-census then. Prior TMPIMAGE285 hours 7.932/9.436/7.936 at its probe, TMPIMAGE284 hours 7.964/9.469/7.968 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage286.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7667692,
NONZERO_TOTAL_BYTES_DU 1366814716, ALL_PHASE_DU_TOTAL 1367137547,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.900/9.404/7.904,
prior 7.932/9.436/7.936,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status207
tmp/phase-release248 tmp/phase-hangsynth194
tmp/phase-health264 tmp/phase-assets273
tmp/phase-stocksess53 tmp/phase-push306
tmp/phase-tmpimage286
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-hangsynth194
tmp/phase-health264 tmp/phase-assets272
tmp/phase-health263 tmp/phase-status207 tmp/phase-stocksess53
tmp/stockxbl/xbl.elf,
delta arithmetic 7667692-7619498=48194,
1366814716-1366766522=48194, 1367137547-1367089353=48194,
28-30=-2, 5-6=-1, 23-24=-1,
6501605376, 6519803904,
-18198528, -98304, 0,
52552, 2993, 1365, 57594, 30271, 17516, 17.453, 16.830, 16.706, 14.595,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage286-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage286/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage286-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage286-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage286-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage286-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage286.py`,
`logs/phase-tmpimage286-*.log`.
