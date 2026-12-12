# TMPIMAGE215 audit — `tmp/phase-*` census #215 (REPORT ONLY)
Lane TMPIMAGE215. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage215/` (census script, removed
at end, verified absent).
Logs: `logs/phase-tmpimage215-*.log`.
Harness: `scripts/test-tmpimage215.py`.
Sources read: `TMPIMAGE214-AUDIT.md` (29 dirs excl. own, 5 nonzero
 7618924 B depth≤2 / 1366765948 B du, 24 zero, stale 0,
 stockxbl keeper 4194304 B; HOLD trio fd10 11.698h /
 drivers2 13.202h / pack10 11.702h remaining then at
 2026-12-12T08:44:43+02:00 probe, crossings TODAY
 2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
 drivers2 / 2026-12-12T20:26:51+02:00 pack10,
 conditional 1366644356 B), `ASSETS206-AUDIT.md` sibling
 snapshot-or-absent (PRESENT 28861 B at probe below, logs 9,
 scratch ABSENT).
Primary evidence: `logs/phase-tmpimage215-census.log` (probe
 2026-12-12T08:46:57+02:00, cutoff 2026-12-11T08:46:57+02:00;
 end listdir re-check in same log 2026-12-12T08:46:57+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status165 audit PRESENT 41993 logs 2 scratch PRESENT;
release182 audit PRESENT 30652 logs 6 scratch ABSENT;
hangsynth150 audit ABSENT logs 0 scratch PRESENT;
shafix85 audit PRESENT 6376 logs 5 scratch ABSENT;
assets206 audit PRESENT 28861 logs 9 scratch ABSENT;
devsess37 audit PRESENT 20098 logs 5 scratch ABSENT;
push258 audit ABSENT logs 2 scratch PRESENT;
tmpimage215 audit ABSENT logs 1 scratch PRESENT;
tmpimage214 audit PRESENT 20577 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status165 phase-release182 phase-hangsynth150 phase-shafix85 phase-assets206 phase-devsess37 phase-push258 phase-tmpimage215.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 3 of 7 briefed slots excl. own (phase-hangsynth150, phase-push258, phase-status165 present; phase-assets206, phase-devsess37, phase-release182, phase-shafix85 no dir at snapshot).
Own `phase-tmpimage215` excluded from counts.
Churn TMPIMAGE214 probe (2026-12-12T08:44:43+02:00) -> this probe scan (2026-12-12T08:46:57+02:00):
`phase-assets206`, `phase-health198` dirs gone vs TMPIMAGE214 census;
`phase-assets207`, `phase-hangsynth150`, `phase-status165` dirs new at census snapshot vs TMPIMAGE214 census (next-generation lanes, assets207 not briefed-ACTIVE this lane classed ACTIVE-UNKNOWN/ZERO <24h);
guard trio + ipa + muperfect unchanged;
ASSETS206 audit PRESENT 28861 at probe (logs 9, scratch ABSENT) and at endprobe (PRESENT 28861, logs 9, scratch ABSENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T08:46:57+02:00 -> 2026-12-12T08:46:57+02:00: dir list 30 -> 30 excl. own (+0, listdir only, no sizes);
sibling snapshots probe vs endprobe differ logs only: devsess37 logs 5 -> 7, push258 logs 2 -> 3; all other sibling fields identical.
Endprobe siblings: status165 audit PRESENT 41993 logs 2 scratch PRESENT; release182 audit PRESENT 30652 logs 6 scratch ABSENT; hangsynth150 audit ABSENT logs 0 scratch PRESENT; shafix85 audit PRESENT 6376 logs 5 scratch ABSENT; assets206 audit PRESENT 28861 logs 9 scratch ABSENT; devsess37 audit PRESENT 20098 logs 7 scratch ABSENT; push258 audit ABSENT logs 3 scratch PRESENT; tmpimage215 audit ABSENT logs 1 scratch PRESENT; tmpimage214 audit PRESENT 20577 logs 6 scratch ABSENT.
Disk watch: census-live DF_FREE_LIVE 7537676288 at probe
(census log). TMPIMAGE214 probe token 7540678656.
Arithmetic: 7537676288-7540678656=-3002368
Arithmetic: 7675862-7618924=56938
Arithmetic: 1366822886-1366765948=56938
Arithmetic: 1367145717-1367088779=56938
Arithmetic: 30-29=1
Arithmetic: 6-5=1
Arithmetic: 24-24=0
Arithmetic: 7618924-3784+54962+5760=7675862
Arithmetic: -3784+54962+5760=56938
Arithmetic: 54962+5760=60722
Arithmetic: 11997+1668659+54962+117808+5816676+5760=7675862
Arithmetic: 430722241+929689528+54962+117808+6232587+5760=1366822886
Arithmetic: 1366822886+322831=1367145717
Live free vs TMPIMAGE214 probe by -3002368 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7537676288 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7675862
- NONZERO_TOTAL_BYTES_DU 1366822886
- ALL_PHASE_DU_TOTAL 1367145717
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7537676288

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-214 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage215` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status165/release182/hangsynth150/shafix85/assets206/devsess37/push258 + own — 3 of 7 briefed present at snapshot scan: hangsynth150, push258, status165);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-assets207).

## Delta vs TMPIMAGE214

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE214:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE214 census scan: `phase-assets206`, `phase-health198`.
New at census snapshot scan: `phase-assets207`, `phase-hangsynth150`, `phase-status165`.
Changed continuing: guard/ipa/muperfect delta 0.
Phase dirs excl. own 29 -> 30 (+1; +3 new (assets207, hangsynth150, status165) -2 gone (assets206, health198) = +1; scan snapshot 30, endprobe 30).
Depth≤2 nonzero total 7618924 -> 7675862 (+56938; gone nonzero -3784 (assets206 3784),
new/changed nonzero +60722 (hangsynth150 54962, status165 5760),
gone zero -1 dir (health198),
new zero +1 dir (assets207),
guard/ipa/muperfect delta 0,
net +56938).
Arithmetic: 7675862-7618924=56938
Arithmetic: 1366822886-1366765948=56938
Arithmetic: 1367145717-1367088779=56938
Arithmetic: 30-29=1
Arithmetic: 6-5=1
Arithmetic: 24-24=0
Arithmetic: 7618924-3784+54962+5760=7675862
DU nonzero total 1366765948 -> 1366822886 (+56938). All-phase du
total 1367088779 -> 1367145717 (+56938). Zero count 24 -> 24
(depth≤2; gone zero health198, gone nonzero assets206, new zero assets207, new nonzero hangsynth150/status165).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS206 audit PRESENT 28861 at probe and at endprobe, scratch ABSENT at both census snapshots; snapshot values above govern. TMPIMAGE214 audit PRESENT at probe (20577 B, logs 6, scratch ABSENT). Status165 audit PRESENT 41993, release182 PRESENT 30652, shafix85 PRESENT 6376, devsess37 PRESENT 20098 at probe.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T08:46:57+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.514h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.582h) |
| tmp/phase-assets207 | 0 | 0 | 0 | 2026-12-12T08:46:54+02:00 | 2026-12-12T08:46:54+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.001h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.883h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.131h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.819h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.165h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 11.661h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.789h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.789h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.788h) |
| tmp/phase-hangsynth150 | 54962 | 54962 | 2 | 2026-12-12T08:46:15+02:00 | 2026-12-12T08:46:15+02:00 | ACTIVE briefed (<24h, 0.012h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.788h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 13.069h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.782h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.783h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.782h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 11.665h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.435h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.333h) |
| tmp/phase-push258 | 0 | 0 | 0 | 2026-12-12T08:44:08+02:00 | 2026-12-12T08:44:08+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.047h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.734h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.734h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.733h) |
| tmp/phase-status165 | 5760 | 5760 | 1 | 2026-12-12T08:45:08+02:00 | 2026-12-12T08:45:08+02:00 | ACTIVE briefed (<24h, 0.030h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.733h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.946h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.333h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.433h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.743h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-assets206, tmp/phase-devsess37, tmp/phase-release182, tmp/phase-shafix85 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-hangsynth150, tmp/phase-push258, tmp/phase-status165.
Endprobe churn: +0 30 -> 30 excl. own (listdir only); sibling snapshots probe vs endprobe differ logs only (devsess37 5 -> 7, push258 2 -> 3).
ASSETS206 sibling audit PRESENT 28861 at probe and at endprobe (logs 9, scratch ABSENT at both census snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 3 of 7 briefed slots excl. own at snapshot scan; endprobe 30 excl. own).
Nonzero depth≤2 total 7675862 B; nonzero `du -sb` total
1366822886 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367145717 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (13.692h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (13.069h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(10.835h old); touch newest 2026-12-11T19:50:13+02:00 (12.946h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:46:57+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE214/TMPIMAGE213/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:46:57+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE214 tokens
(untouched vs TMPIMAGE214); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 11.661 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.165 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 11.665 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:46:57+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 11.661h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.165h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 11.665h remaining). Live depth≤2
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
status165/release182/hangsynth150/shafix85/assets206/devsess37/push258/tmpimage215 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE214 hours 11.698/13.202/11.702 at its probe, TMPIMAGE213 hours 11.731/13.235/11.735 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage215.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7675862,
NONZERO_TOTAL_BYTES_DU 1366822886, ALL_PHASE_DU_TOTAL 1367145717,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 11.661/13.165/11.665,
prior 11.698/13.202/11.702,
prior2 11.731/13.235/11.735,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status165
tmp/phase-release182 tmp/phase-hangsynth150
tmp/phase-shafix85 tmp/phase-assets206
tmp/phase-devsess37 tmp/phase-push258
tmp/phase-tmpimage215
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/phase-assets207 tmp/phase-health198
tmp/stockxbl/xbl.elf,
delta arithmetic 7675862-7618924=56938,
1366822886-1366765948=56938, 1367145717-1367088779=56938,
30-29=1, 6-5=1, 24-24=0,
7537676288, 7540678656,
-3002368, 56938, 13.692, 13.069, 12.946, 10.835,
41993, 30652, 6376, 28861, 20098, 20577, 54962, 5760, 3784,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage215-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage215/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage215-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage215-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage215-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage215-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage215.py`,
`logs/phase-tmpimage215-*.log`.
