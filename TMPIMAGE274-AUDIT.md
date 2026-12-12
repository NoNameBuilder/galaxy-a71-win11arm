# TMPIMAGE274 audit — `tmp/phase-*` census #274 (REPORT ONLY)
Lane TMPIMAGE274. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage274/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage274-*.log`.
Harness: `scripts/test-tmpimage274.py`.
Sources read: `TMPIMAGE273-AUDIT.md` (30 dirs excl. own scan, 6 nonzero
7665709 predecessor token 7665709 B depth≤2 / 1366812733 B du,
24 zero, stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 8.345h /
drivers2 9.849h / pack10 8.348h remaining then at
2026-12-12T12:05:56+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6542139392 at TMPIMAGE273), `ASSETS260-AUDIT.md` sibling
snapshot-or-absent (PRESENT at probe below, logs 6, scratch True).
Primary evidence: `logs/phase-tmpimage274-census.log` (probe
2026-12-12T12:07:34+02:00, cutoff 2026-12-11T12:07:34+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status200 audit ABSENT logs 3 scratch False;
release235 audit PRESENT 29271 logs 6 scratch False;
hangsynth185 audit ABSENT logs 1 scratch True;
health252 audit ABSENT logs 17 scratch True;
assets260 audit PRESENT 22106 logs 6 scratch True;
pitgate46 audit PRESENT 10340 logs 5 scratch False;
push298 audit ABSENT logs 2 scratch True;
tmpimage274 audit ABSENT logs 1 scratch True (own census log at probe).
ACTIVE_NAMES phase-assets260 phase-hangsynth185 phase-health252 phase-pitgate46 phase-push298 phase-release235 phase-status200 phase-tmpimage274.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed slots excl. own (phase-assets260, phase-hangsynth185, phase-health252, phase-push298 present; phase-status200, phase-release235, phase-pitgate46 no dir at snapshot).
Own `phase-tmpimage274` excluded from counts.
Churn TMPIMAGE273 probe (2026-12-12T12:05:56+02:00) -> this probe scan (2026-12-12T12:07:34+02:00):
`phase-health252`, `phase-push298` dirs new at census snapshot scan vs TMPIMAGE273 census scan;
`phase-health251`, `phase-stocksess50` dirs gone vs TMPIMAGE273 census scan;
`phase-assets260` size changed 2842 -> 2882 (+40, dir/newest mtime 2026-12-12T12:07:27+02:00 during census, volatile);
guard trio + ipa + muperfect unchanged;
ASSETS260 audit PRESENT 22106 at probe (logs 6, scratch True); sibling snapshot-or-absent recorded (filled since TMPIMAGE273 ABSENT).
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 30 -> 30 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6539292672 at probe
(census log). TMPIMAGE273 probe token 6542139392.
Arithmetic: 7672447-7665709=6738
Arithmetic: 1366819471-1366812733=6738
Arithmetic: 1367142302-1367135564=6738
Arithmetic: 30-30=0
Arithmetic: 8-6=2
Arithmetic: 22-24=-2
Arithmetic: 2311+4387+40=6738
Arithmetic: 2882-2842=40
Arithmetic: 1668659+11997+5816676+117808+47727+2882+2311+4387=7672447
Arithmetic: 430722241+929689528+6232587+117808+47727+2882+2311+4387=1366819471
Arithmetic: 1366819471+322831=1367142302
Arithmetic: 6539292672-6542139392=-2846720
Arithmetic: 6539292672-6541246464=-1953792
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 8.345-8.318=0.027
Live free vs TMPIMAGE273 probe by -2846720 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6539292672 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 8
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7672447
- NONZERO_TOTAL_BYTES_DU 1366819471
- ALL_PHASE_DU_TOTAL 1367142302
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6539292672
- DF_FREE_END 6539292672

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-273 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage274` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status200/release235/hangsynth185/health252/assets260/pitgate46/push298 + own — tmp/phase-status200 tmp/phase-release235 tmp/phase-hangsynth185 tmp/phase-health252 tmp/phase-assets260 tmp/phase-pitgate46 tmp/phase-push298 tmp/phase-tmpimage274 — 4 of 7 briefed present at snapshot scan: assets260, hangsynth185, health252, push298);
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

## Delta vs TMPIMAGE273

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE273:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-health252` (2311 nonzero, ACTIVE briefed), `phase-push298` (4387 nonzero, ACTIVE briefed). Gone vs TMPIMAGE273 census scan: `phase-health251` (0 zero), `phase-stocksess50` (0 zero). Changed guard/ipa/muperfect: none. Changed briefed: `phase-assets260` 2842 -> 2882 (+40, mtime during census).
Phase dirs excl. own 30 -> 30 (+0; +2 new (health252, push298) -2 gone (health251, stocksess50) = +0; scan snapshot 30, census end 30).
Depth≤2 nonzero total 7665709 -> 7672447 (+6738; assets260 2842 -> 2882 +40, health252 0 -> 2311 new, push298 0 -> 4387 new, new nonzero +2 dir, gone zero health251/stocksess50 -2 dir, net nonzero +2, net zero -2, guard/ipa/muperfect/hangsynth185 delta 0, net +6738).
DU nonzero total 1366812733 -> 1366819471 (+6738). All-phase du
total 1367135564 -> 1367142302 (+6738). Zero count 24 -> 22
(depth≤2; gone zero health251/stocksess50 -2, new dirs nonzero no zero effect; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS260 audit PRESENT 22106 at probe (logs 6, scratch True at census snapshot); snapshot-or-absent recorded, sibling may churn after. TMPIMAGE273 audit PRESENT (see prior census). Status200 audit ABSENT at probe (logs 3, scratch False); release235 PRESENT at probe (29271, logs 6, scratch False); hangsynth185 ABSENT at probe (logs 1, scratch True); health252 ABSENT at probe (logs 17, scratch True); assets260 PRESENT at probe (22106, logs 6, scratch True); pitgate46 PRESENT at probe (10340, logs 5, scratch False); push298 ABSENT at probe (logs 2, scratch True). Endprobe churn 0 (30 -> 30).
Briefed-ACTIVE absent dirs at scan: tmp/phase-status200, tmp/phase-release235, tmp/phase-pitgate46 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets260, tmp/phase-hangsynth185, tmp/phase-health252, tmp/phase-push298.
Guard trio fd10/drivers2/pack10 remaining then 8.345/9.849/8.348 at TMPIMAGE273 probe -> now 8.318/9.822/8.321 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:07:34+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.857h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 4.926h) |
| tmp/phase-assets260 | 2882 | 2882 | 1 | 2026-12-12T12:07:27+02:00 | 2026-12-12T12:07:27+02:00 | ACTIVE briefed (<24h, 0.002h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.227h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.474h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.163h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.822h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 8.318h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.133h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.132h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.131h) |
| tmp/phase-hangsynth185 | 47727 | 47727 | 1 | 2026-12-12T11:04:02+02:00 | 2026-12-12T11:04:02+02:00 | ACTIVE briefed (<24h, 1.059h) |
| tmp/phase-health252 | 2311 | 2311 | 1 | 2026-12-12T12:07:17+02:00 | 2026-12-12T12:07:17+02:00 | ACTIVE briefed (<24h, 0.005h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.131h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 16.413h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.126h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.127h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.125h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 8.321h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.779h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.676h) |
| tmp/phase-push298 | 4387 | 4387 | 2 | 2026-12-12T12:06:41+02:00 | 2026-12-12T12:06:41+02:00 | ACTIVE briefed (<24h, 0.015h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.077h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.077h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.077h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.076h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.289h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.677h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.777h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.086h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status200, tmp/phase-release235, tmp/phase-pitgate46 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets260, tmp/phase-hangsynth185, tmp/phase-health252, tmp/phase-push298.
Endprobe churn: scan 30 -> census end 30 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS260 sibling audit PRESENT 22106 at probe (logs 6, scratch True at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
4 of 7 briefed slots excl. own at snapshot scan; census end 30 excl. own).
Nonzero depth≤2 total 7672447 B; nonzero `du -sb` total
1366819471 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367142302 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.036h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (16.413h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.178h old); touch newest 2026-12-11T19:50:13+02:00 (16.289h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:07:34+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE273/TMPIMAGE272/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:07:34+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE273 tokens
(untouched vs TMPIMAGE273); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 8.318 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.822 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 8.321 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:07:34+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 8.318h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 9.822h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 8.321h remaining). Live depth≤2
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
status200/release235/hangsynth185/health252/assets260/pitgate46/push298/tmpimage274 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE273 hours 8.345/9.849/8.348 at its probe, TMPIMAGE272 hours 9.404/10.908/9.407 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage274.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7672447,
NONZERO_TOTAL_BYTES_DU 1366819471, ALL_PHASE_DU_TOTAL 1367142302,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 8.318/9.822/8.321,
prior 8.345/9.849/8.348,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status200
tmp/phase-release235 tmp/phase-hangsynth185
tmp/phase-health252 tmp/phase-assets260
tmp/phase-pitgate46 tmp/phase-push298
tmp/phase-tmpimage274
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health251
tmp/phase-stocksess50
tmp/stockxbl/xbl.elf,
delta arithmetic 7672447-7665709=6738,
1366819471-1366812733=6738, 1367142302-1367135564=6738,
30-30=0, 8-6=2, 22-24=-2,
6539292672, 6542139392,
-2846720, -1953792, 6738,
22106, 29271, 10340, 2882, 2311, 4387, 2842, 17.036, 16.413, 16.289, 14.178,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage274-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage274/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage274-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage274-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage274-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage274-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage274.py`,
`logs/phase-tmpimage274-*.log`.
