# TMPIMAGE214 audit — `tmp/phase-*` census #214 (REPORT ONLY)
Lane TMPIMAGE214. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage214/` (census script, removed
at end, verified absent).
Logs: `logs/phase-tmpimage214-*.log`.
Harness: `scripts/test-tmpimage214.py`.
Sources read: `TMPIMAGE213-AUDIT.md` (31 dirs excl. own, 5 nonzero
 7618389 B depth≤2 / 1366765413 B du, 26 zero, stale 0,
 stockxbl keeper 4194304 B; HOLD trio fd10 11.731h /
 drivers2 13.235h / pack10 11.735h remaining then at
 2026-12-12T08:42:46+02:00 probe, crossings TODAY
 2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
 drivers2 / 2026-12-12T20:26:51+02:00 pack10,
 conditional 1366644356 B), `ASSETS205-AUDIT.md` sibling
 snapshot-or-absent (PRESENT 27893 B at probe below, logs 9,
 scratch ABSENT; was ABSENT in TMPIMAGE213).
Primary evidence: `logs/phase-tmpimage214-census.log` (probe
 2026-12-12T08:44:43+02:00, cutoff 2026-12-11T08:44:43+02:00;
 end listdir re-check in same log 2026-12-12T08:44:43+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status164 audit PRESENT 43410 logs 5 scratch ABSENT;
release181 audit PRESENT 30166 logs 6 scratch ABSENT;
hangsynth149 audit ABSENT logs 6 scratch ABSENT;
health197 audit PRESENT 24210 logs 19 scratch ABSENT;
assets205 audit PRESENT 27893 logs 9 scratch ABSENT;
pitgate34 audit PRESENT 8884 logs 6 scratch ABSENT;
push257 audit PRESENT 3848 logs 6 scratch ABSENT;
tmpimage214 audit ABSENT logs 1 scratch PRESENT;
tmpimage213 audit PRESENT 20777 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status164 phase-release181 phase-hangsynth149 phase-health197 phase-assets205 phase-pitgate34 phase-push257 phase-tmpimage214.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 0 of 7 briefed slots excl. own (status164, release181, hangsynth149, health197, assets205, pitgate34, push257 all no dir at snapshot; all briefed lanes audit/scratch churned to finished/absent by probe — snapshot only).
Own `phase-tmpimage214` excluded from counts.
Churn TMPIMAGE213 probe (2026-12-12T08:42:46+02:00) -> this probe scan (2026-12-12T08:44:43+02:00):
`phase-assets205`, `phase-health197`, `phase-push257`, `phase-release181`, `phase-stocksess37` dirs gone vs TMPIMAGE213 census;
`phase-assets206`, `phase-health198`, `phase-push258` dirs new at census snapshot vs TMPIMAGE213 census (next-generation lanes, not briefed-ACTIVE this lane, classed ACTIVE-UNKNOWN <24h);
guard trio + ipa + muperfect unchanged;
ASSETS205 audit PRESENT 27893 at probe (logs 9, scratch ABSENT) and at endprobe (PRESENT 27893, logs 9, scratch ABSENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T08:44:43+02:00 -> 2026-12-12T08:44:43+02:00: dir list 29 -> 29 excl. own (+0, listdir only, no sizes);
sibling snapshots probe vs endprobe identical.
Endprobe siblings: status164 audit PRESENT 43410 logs 5 scratch ABSENT; release181 audit PRESENT 30166 logs 6 scratch ABSENT; hangsynth149 audit ABSENT logs 6 scratch ABSENT; health197 audit PRESENT 24210 logs 19 scratch ABSENT; assets205 audit PRESENT 27893 logs 9 scratch ABSENT; pitgate34 audit PRESENT 8884 logs 6 scratch ABSENT; push257 audit PRESENT 3848 logs 6 scratch ABSENT; tmpimage214 audit ABSENT logs 1 scratch PRESENT; tmpimage213 audit PRESENT 20777 logs 6 scratch ABSENT.
Disk watch: census-live DF_FREE_LIVE 7540678656 at probe
(census log). TMPIMAGE213 probe token 7551410176.
Arithmetic: 7540678656-7551410176=-10731520
Arithmetic: 7618924-7618389=535
Arithmetic: 1366765948-1366765413=535
Arithmetic: 1367088779-1367088244=535
Arithmetic: 29-31=-2
Arithmetic: 5-5=0
Arithmetic: 24-26=-2
Arithmetic: 7618389-3249+3784=7618924
Arithmetic: -3249+3784=535
Arithmetic: 11997+1668659+117808+5816676+3784=7618924
Arithmetic: 430722241+929689528+117808+6232587+3784=1366765948
Arithmetic: 1366765948+322831=1367088779
Live free vs TMPIMAGE213 probe by -10731520 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7540678656 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7618924
- NONZERO_TOTAL_BYTES_DU 1366765948
- ALL_PHASE_DU_TOTAL 1367088779
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7540678656

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-213 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage214` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status164/release181/hangsynth149/health197/assets205/pitgate34/push257 + own — none of the 7 briefed present at snapshot scan, all absent);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-assets206, phase-health198, phase-push258).

## Delta vs TMPIMAGE213

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE213:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE213 census scan: `phase-assets205`, `phase-health197`, `phase-push257`, `phase-release181`, `phase-stocksess37`.
New at census snapshot scan: `phase-assets206`, `phase-health198`, `phase-push258`.
Changed continuing: guard/ipa/muperfect delta 0.
Phase dirs excl. own 31 -> 29 (-2; +3 new (assets206, health198, push258) -5 gone (assets205, health197, push257, release181, stocksess37) = -2; scan snapshot 29, endprobe 29).
Depth≤2 nonzero total 7618389 -> 7618924 (+535; gone nonzero -3249 (assets205 3249),
new/changed nonzero +3784 (assets206 3784),
gone zero -4 dirs (health197, push257, release181, stocksess37),
new zero +2 dirs (health198, push258),
guard/ipa/muperfect delta 0,
net +535).
Arithmetic: 7618924-7618389=535
Arithmetic: 1366765948-1366765413=535
Arithmetic: 1367088779-1367088244=535
Arithmetic: 29-31=-2
Arithmetic: 5-5=0
Arithmetic: 24-26=-2
Arithmetic: 7618389-3249+3784=7618924
DU nonzero total 1366765413 -> 1366765948 (+535). All-phase du
total 1367088244 -> 1367088779 (+535). Zero count 26 -> 24
(depth≤2; gone zero health197/push257/release181/stocksess37, gone nonzero assets205, new zero health198/push258, new nonzero assets206).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS205 audit PRESENT 27893 at probe and at endprobe, scratch ABSENT at both census snapshots; snapshot values above govern. TMPIMAGE213 audit PRESENT at probe (20777 B, logs 6, scratch ABSENT). Status164 audit PRESENT 43410, health197 PRESENT 24210, pitgate34 PRESENT 8884, push257 PRESENT 3848 at probe.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T08:44:43+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.477h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.545h) |
| tmp/phase-assets206 | 3784 | 3784 | 1 | 2026-12-12T08:44:34+02:00 | 2026-12-12T08:44:34+02:00 | ACTIVE-UNKNOWN (<24h, 0.002h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.846h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.094h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.782h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.202h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 11.698h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.752h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.752h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.751h) |
| tmp/phase-health198 | 0 | 0 | 0 | 2026-12-12T08:44:09+02:00 | 2026-12-12T08:44:09+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.009h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.751h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 13.032h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.745h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.746h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.744h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 11.702h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.398h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.296h) |
| tmp/phase-push258 | 0 | 0 | 0 | 2026-12-12T08:44:08+02:00 | 2026-12-12T08:44:08+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.010h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.697h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.696h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.696h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.696h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.908h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.296h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.396h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.706h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status164, tmp/phase-release181, tmp/phase-hangsynth149, tmp/phase-health197, tmp/phase-assets205, tmp/phase-pitgate34, tmp/phase-push257 no dir at snapshot scan.
Endprobe churn: +0 29 -> 29 excl. own (listdir only); sibling snapshots probe vs endprobe identical.
ASSETS205 sibling audit PRESENT 27893 at probe and at endprobe (logs 9, scratch ABSENT at both census snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 0 of 7 briefed slots excl. own at snapshot scan; endprobe 29 excl. own).
Nonzero depth≤2 total 7618924 B; nonzero `du -sb` total
1366765948 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367088779 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (13.655h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (13.032h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(10.797h old); touch newest 2026-12-11T19:50:13+02:00 (12.908h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:44:43+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE213/TMPIMAGE212/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:44:43+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE213 tokens
(untouched vs TMPIMAGE213); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 11.698 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.202 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 11.702 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:44:43+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 11.698h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.202h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 11.702h remaining). Live depth≤2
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
status164/release181/hangsynth149/health197/assets205/pitgate34/push257/tmpimage214 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE213 hours 11.731/13.235/11.735 at its probe, TMPIMAGE212 hours 11.764/13.268/11.768 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage214.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7618924,
NONZERO_TOTAL_BYTES_DU 1366765948, ALL_PHASE_DU_TOTAL 1367088779,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 11.698/13.202/11.702,
prior 11.731/13.235/11.735,
prior2 11.764/13.268/11.768,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status164
tmp/phase-release181 tmp/phase-hangsynth149
tmp/phase-health197 tmp/phase-assets205
tmp/phase-pitgate34 tmp/phase-push257
tmp/phase-tmpimage214
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/phase-assets206 tmp/phase-health198 tmp/phase-push258
tmp/phase-stocksess37
tmp/stockxbl/xbl.elf,
delta arithmetic 7618924-7618389=535,
1366765948-1366765413=535, 1367088779-1367088244=535,
29-31=-2, 5-5=0, 24-26=-2,
7540678656, 7551410176,
-10731520, 535, 13.655, 13.032, 12.908, 10.797,
43410, 30166, 24210, 27893, 8884, 3848, 20777, 3784, 3249,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage214-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage214/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage214-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage214-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage214-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage214-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage214.py`,
`logs/phase-tmpimage214-*.log`.
