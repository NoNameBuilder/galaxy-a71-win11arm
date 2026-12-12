# TMPIMAGE287 audit — `tmp/phase-*` census #287 (REPORT ONLY)
Lane TMPIMAGE287. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage287/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage287-*.log`.
Harness: `scripts/test-tmpimage287.py`.
Sources read: `TMPIMAGE286-AUDIT.md` (28 dirs excl. own scan, 5 nonzero
7667692 B depth≤2 / 1366814716 B du, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.900h /
drivers2 9.404h / pack10 7.904h remaining then at
2026-12-12T12:32:35+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6501605376 at TMPIMAGE286),
`ASSETS273-AUDIT.md` sibling snapshot-or-absent PRESENT at probe below (24117 B, logs 10, scratch False).
Primary evidence: `logs/phase-tmpimage287-census.log` (probe
2026-12-12T12:34:02+02:00, cutoff 2026-12-11T12:34:02+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status208 audit ABSENT logs 1 scratch True;
release249 audit PRESENT 30108 logs 3 scratch False;
hangsynth195 audit ABSENT logs 0 scratch False;
health264 audit PRESENT 19243 logs 19 scratch False;
assets273 audit PRESENT 24117 logs 10 scratch False;
devsess52 audit ABSENT logs 2 scratch True;
push306 audit ABSENT logs 4 scratch True;
tmpimage287 audit ABSENT logs 1 scratch True (own census log at probe).
ACTIVE_NAMES phase-status208 phase-release249 phase-hangsynth195 phase-health264 phase-assets273 phase-devsess52 phase-push306 phase-tmpimage287.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-status208, phase-devsess52, phase-push306 present; phase-release249, phase-hangsynth195, phase-health264, phase-assets273 no dir at snapshot).
Own `phase-tmpimage287` excluded from counts.
Churn TMPIMAGE286 probe (2026-12-12T12:32:35+02:00) -> this probe scan (2026-12-12T12:34:02+02:00):
`phase-devsess52`, `phase-health265`, `phase-push306`, `phase-status208` dirs new at census snapshot scan vs TMPIMAGE286 census scan;
`phase-hangsynth194`, `phase-health264` dirs gone vs TMPIMAGE286 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS273 audit PRESENT at probe (24117 B, logs 10, scratch False); sibling snapshot recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 30 -> 31 excl. own (listdir only, no sizes; `phase-assets274` added at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6478135296 at probe
(census log). TMPIMAGE286 probe token 6501605376.
DF_FREE_END 6476963840 at census end (churn during census).
Arithmetic: 7619369-7667692=-48323
Arithmetic: 1366766393-1366814716=-48323
Arithmetic: 1367089224-1367137547=-48323
Arithmetic: 30-28=2
Arithmetic: 6-5=1
Arithmetic: 24-23=1
Arithmetic: 3517+712-52552=-48323
Arithmetic: 1668659+11997+5816676+117808+3517+712=7619369
Arithmetic: 929689528+430722241+6232587+117808+3517+712=1366766393
Arithmetic: 1366766393+322831=1367089224
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+3517=1366765681
Arithmetic: 1366765681+712=1366766393
Arithmetic: 6478135296-6501605376=-23470080
Arithmetic: 6476963840-6478135296=-1171456
Arithmetic: 6476963840-6501605376=-24641536
Arithmetic: 7.900-7.876=0.024
Arithmetic: 9.404-9.381=0.023
Arithmetic: 7.904-7.880=0.024
Live free vs TMPIMAGE286 probe by -23470080 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6478135296 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7619369
- NONZERO_TOTAL_BYTES_DU 1366766393
- ALL_PHASE_DU_TOTAL 1367089224
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6478135296
- DF_FREE_END 6476963840

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-286 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage287` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status208/release249/hangsynth195/health264/assets273/devsess52/push306 + own — tmp/phase-status208 tmp/phase-release249 tmp/phase-hangsynth195 tmp/phase-health264 tmp/phase-assets273 tmp/phase-devsess52 tmp/phase-push306 tmp/phase-tmpimage287 — 3 of 7 briefed present at snapshot scan: status208, devsess52, push306);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-health265).

## Delta vs TMPIMAGE286

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE286:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-devsess52` (3517 nonzero, ACTIVE briefed), `phase-health265` (0 zero, ACTIVE-UNKNOWN not briefed), `phase-push306` (712 nonzero, ACTIVE briefed), `phase-status208` (0 zero, ACTIVE briefed). Gone vs TMPIMAGE286 census scan: `phase-hangsynth194` (52552 nonzero), `phase-health264` (0 zero). Changed among survivors: none noted (guard trio/ipa/muperfect exact; other survivors zero unchanged).
Phase dirs excl. own 28 -> 30 (+2; +4 new (devsess52, health265, push306, status208) -2 gone (hangsynth194, health264) = +2; scan snapshot 30, census end 31).
Depth≤2 nonzero total 7667692 -> 7619369 (-48323; devsess52 0 -> 3517 new, push306 0 -> 712 new, hangsynth194 52552 -> gone, new nonzero +2 dir, gone nonzero -1 dir, net nonzero +1 (5 -> 6), net zero +1 (23 -> 24), guard/ipa/muperfect delta 0, net -48323).
DU nonzero total 1366814716 -> 1366766393 (-48323). All-phase du
total 1367137547 -> 1367089224 (-48323). Zero count 23 -> 24
(depth≤2; gone zero health264 -1 zero, new zero health265/status208 +2 zero, new nonzero devsess52/push306 no zero effect, gone nonzero hangsynth194 -1 nonzero no zero effect, net +1; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS273 audit PRESENT at probe (24117 B, logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE286 audit PRESENT (see prior census). Status208 ABSENT at probe (logs 1, scratch True); release249 PRESENT at probe (30108, logs 3, scratch False); hangsynth195 ABSENT at probe (logs 0, scratch False); health264 PRESENT at probe (19243, logs 19, scratch False); assets273 PRESENT at probe (24117, logs 10, scratch False); devsess52 ABSENT at probe (logs 2, scratch True); push306 ABSENT at probe (logs 4, scratch True). Endprobe churn +1 (30 -> 31, assets274 added).
Briefed-ACTIVE absent dirs at scan: tmp/phase-release249, tmp/phase-hangsynth195, tmp/phase-health264, tmp/phase-assets273 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status208, tmp/phase-devsess52, tmp/phase-push306.
Guard trio fd10/drivers2/pack10 remaining then 7.900/9.404/7.904 at TMPIMAGE286 probe -> now 7.876/9.381/7.880 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:34:02+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.299h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.367h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.668h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.915h) |
| tmp/phase-devsess52 | 3517 | 3517 | 1 | 2026-12-12T12:33:54+02:00 | 2026-12-12T12:33:54+02:00 | ACTIVE briefed (<24h, 0.002h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.604h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.381h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.876h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.574h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.573h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.573h) |
| tmp/phase-health265 | 0 | 0 | 0 | 2026-12-12T12:33:56+02:00 | 2026-12-12T12:33:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.002h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.572h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 16.854h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.567h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.568h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.566h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.880h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.220h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.118h) |
| tmp/phase-push306 | 712 | 712 | 1 | 2026-12-12T12:33:43+02:00 | 2026-12-12T12:33:43+02:00 | ACTIVE briefed (<24h, 0.005h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.518h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.518h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.518h) |
| tmp/phase-status208 | 0 | 0 | 0 | 2026-12-12T12:32:57+02:00 | 2026-12-12T12:32:57+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.018h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.517h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.730h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.118h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.218h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.528h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release249, tmp/phase-hangsynth195, tmp/phase-health264, tmp/phase-assets273 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status208, tmp/phase-devsess52, tmp/phase-push306.
Endprobe churn: scan 30 -> census end 31 (phase-assets274 added at end re-check; snapshot table above is scan counts).
ASSETS273 sibling audit PRESENT at probe (24117 B, logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 31 excl. own).
Nonzero depth≤2 total 7619369 B; nonzero `du -sb` total
1366766393 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367089224 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.477h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (16.854h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.619h old); touch newest 2026-12-11T19:50:13+02:00 (16.730h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:34:02+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE286/TMPIMAGE285/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:34:02+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE286 tokens
(untouched vs TMPIMAGE286); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.876 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.381 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.880 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:34:02+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.876h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 9.381h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 7.880h remaining). Live depth≤2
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
status208/release249/hangsynth195/health264/assets273/devsess52/push306/tmpimage287 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE286 hours 7.900/9.404/7.904 at its probe, TMPIMAGE285 hours 7.932/9.436/7.936 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage287.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7619369,
NONZERO_TOTAL_BYTES_DU 1366766393, ALL_PHASE_DU_TOTAL 1367089224,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.876/9.381/7.880,
prior 7.900/9.404/7.904,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status208
tmp/phase-release249 tmp/phase-hangsynth195
tmp/phase-health264 tmp/phase-assets273
tmp/phase-devsess52 tmp/phase-push306
tmp/phase-tmpimage287
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health265
tmp/phase-devsess52 tmp/phase-push306 tmp/phase-status208
tmp/phase-hangsynth194 tmp/phase-health264
tmp/stockxbl/xbl.elf,
delta arithmetic 7619369-7667692=-48323,
1366766393-1366814716=-48323, 1367089224-1367137547=-48323,
30-28=2, 6-5=1, 24-23=1,
6478135296, 6501605376,
-23470080, -1171456, 0,
3517, 712, 52552, 30108, 19243, 24117, 17.477, 16.854, 16.730, 14.619,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage287-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage287/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage287-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage287-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage287-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage287-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage287.py`,
`logs/phase-tmpimage287-*.log`.
