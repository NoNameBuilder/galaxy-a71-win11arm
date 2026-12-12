# TMPIMAGE293 audit — `tmp/phase-*` census #293 (REPORT ONLY)
Lane TMPIMAGE293. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage293/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage293-*.log`.
Harness: `scripts/test-tmpimage293.py`.
Sources read: `TMPIMAGE292-AUDIT.md` (32 dirs excl. own scan, 7 nonzero
7655593 B depth≤2 / 1366802617 B du at this census — see Tokens;
292 depth≤2 7655593 B / du 1366802617 B, 25 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.734h /
drivers2 9.239h / pack10 7.738h remaining then at
2026-12-12T12:42:33+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6387224576 at TMPIMAGE292),
`ASSETS278-AUDIT.md` sibling snapshot-or-absent: PRESENT 27256 B at probe below (logs 0, scratch False).
Primary evidence: `logs/phase-tmpimage293-census.log` (probe
2026-12-12T12:44:39+02:00, cutoff 2026-12-11T12:44:39+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status210 audit PRESENT 67439 logs 6 scratch False;
release254 audit PRESENT 30374 logs 5 scratch False;
hangsynth197 audit ABSENT logs 1 scratch True;
health268 audit PRESENT 21925 logs 20 scratch False;
assets278 audit PRESENT 27256 logs 0 scratch False;
devsess53 audit ABSENT logs 2 scratch True;
push309 audit ABSENT logs 1 scratch True;
tmpimage293 audit ABSENT logs 1 scratch True;
tmpimage292 audit PRESENT 22176 logs 6 scratch False;
ACTIVE_NAMES phase-assets278 phase-devsess53 phase-hangsynth197 phase-health268 phase-push309 phase-release254 phase-status210 phase-tmpimage293.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-hangsynth197, phase-devsess53, phase-push309 present; phase-status210, phase-release254, phase-health268, phase-assets278 no dir at snapshot).
Own `phase-tmpimage293` excluded from counts.
Churn TMPIMAGE292 probe (2026-12-12T12:42:33+02:00) -> this probe scan (2026-12-12T12:44:39+02:00):
`phase-assets277` dir gone vs TMPIMAGE292 census scan;
`phase-health267` dir gone vs TMPIMAGE292 census scan;
`phase-push308` dir gone vs TMPIMAGE292 census scan;
`phase-release253` dir gone vs TMPIMAGE292 census scan;
`phase-status210` dir gone vs TMPIMAGE292 census scan;
`phase-devsess53`, dirs new at census snapshot scan vs TMPIMAGE292 census scan;
`phase-push309`, dirs new at census snapshot scan vs TMPIMAGE292 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS278 audit PRESENT 27256 B at probe (logs 0, scratch False); sibling snapshot recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 29 -> 29 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6674833408 at probe
 (census log). TMPIMAGE292 probe token 6387224576.
DF_FREE_END 6674833408 at census end (churn during census).
Arithmetic: 7685514-7655593=29921
Arithmetic: 1366832538-1366802617=29921
Arithmetic: 1367155369-1367125448=29921
Arithmetic: 29-32=-3
Arithmetic: 6-7=-1
Arithmetic: 23-25=-2
Arithmetic: 11997+1668659+68379+117808+5816676+1995=7685514
Arithmetic: 430722241+929689528+68379+117808+6232587+1995=1366832538
Arithmetic: 1366832538+322831=1367155369
Arithmetic: 1366644356+68379+117808+1995=1366832538
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6674833408-6387224576=287608832
Arithmetic: 6674833408-6674833408=0
Arithmetic: 6674833408-6387224576=287608832
Arithmetic: 6674833408-6387191808=287641600
Arithmetic: 7.734-7.699=0.035
Arithmetic: 9.239-9.204=0.035
Arithmetic: 7.738-7.703=0.035
Arithmetic: 68379-0=68379
Arithmetic: 17353+8705+14395=40453
Arithmetic: 1995=1995
Live free vs TMPIMAGE292 probe by 287608832 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6674833408 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7685514
- NONZERO_TOTAL_BYTES_DU 1366832538
- ALL_PHASE_DU_TOTAL 1367155369
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6674833408
- DF_FREE_END 6674833408

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-292 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage293` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status210/release254/hangsynth197/health268/assets278/devsess53/push309 + own — tmp/phase-status210 tmp/phase-release254 tmp/phase-hangsynth197 tmp/phase-health268 tmp/phase-assets278 tmp/phase-devsess53 tmp/phase-push309 tmp/phase-tmpimage293 — 3 of 7 briefed present at snapshot scan: hangsynth197, devsess53, push309);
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

Derived ACTIVE live at probe: status210 audit PRESENT 67439 logs 6 scratch False (no dir at scan); release254 audit PRESENT 30374 logs 5 scratch False (no dir at scan); hangsynth197 audit ABSENT logs 1 scratch True (dir present scan, 68379 B); health268 audit PRESENT 21925 logs 20 scratch False (no dir at scan); assets278 audit PRESENT 27256 logs 0 scratch False (no dir at scan); devsess53 audit ABSENT logs 2 scratch True (dir present scan, ZERO); push309 audit ABSENT logs 1 scratch True (dir present scan, 1995 B).

## Delta vs TMPIMAGE292

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE292:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-devsess53` (0 zero), `phase-push309` (1995 nonzero). Gone vs TMPIMAGE292 census scan: `phase-assets277` (17353 nonzero), `phase-health267` (0 zero), `phase-push308` (8705 nonzero), `phase-release253` (0 zero), `phase-status210` (14395 nonzero). Changed among survivors: phase-hangsynth197 0 -> 68379 (+68379); other survivors unchanged (guard/ipa/muperfect exact; other survivors zero unchanged).
Phase dirs excl. own 32 -> 29 (-3; +2 new -5 gone = -3; scan snapshot 29, census end 29).
Depth≤2 nonzero total 7655593 -> 7685514 (+29921; new nonzero 1995 (push309 + hangsynth197 delta +68379 if present), gone nonzero 40453, net nonzero 6 (7 -> 6), net zero 23 (25 -> 23), guard/ipa/muperfect delta 0).
DU nonzero total 1366802617 -> 1366832538 (+29921). All-phase du
total 1367125448 -> 1367155369 (+29921). Zero count 25 -> 23
(depth≤2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS278 audit PRESENT 27256 B at probe (logs 0, scratch False at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE292 audit PRESENT 22176 (see prior census). status210 PRESENT 67439 at probe (logs 6, scratch False). release254 PRESENT 30374 at probe (logs 5, scratch False). hangsynth197 ABSENT at probe (logs 1, scratch True). health268 PRESENT 21925 at probe (logs 20, scratch False). assets278 PRESENT 27256 at probe (logs 0, scratch False). devsess53 ABSENT at probe (logs 2, scratch True). push309 ABSENT at probe (logs 1, scratch True).
Endprobe churn +0 (29 -> 29).
Briefed-ACTIVE absent dirs at scan: tmp/phase-status210 no dir at snapshot scan, tmp/phase-release254 no dir at snapshot scan, tmp/phase-health268 no dir at snapshot scan, tmp/phase-assets278 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-hangsynth197, tmp/phase-devsess53, tmp/phase-push309.
Briefed set change vs TMPIMAGE292: release254 replaces release253, health268 replaces health267, assets278 replaces assets277, devsess53 replaces stocksess54, push309 replaces push308 (status210/hangsynth197 carried; superseded briefed set this lane).
Guard trio fd10/drivers2/pack10 remaining then 7.734/9.239/7.738 at TMPIMAGE292 probe -> now 7.699/9.204/7.703 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:44:39+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.476h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.544h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.845h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.093h) |
| tmp/phase-devsess53 | 0 | 0 | 0 | 2026-12-12T12:44:09+02:00 | 2026-12-12T12:44:09+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.008h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.781h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.204h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.699h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.751h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.751h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.750h) |
| tmp/phase-hangsynth197 | 68379 | 68379 | 1 | 2026-12-12T12:42:58+02:00 | 2026-12-12T12:44:00+02:00 | ACTIVE briefed nonzero (<24h, 0.011h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.749h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 17.031h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.744h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.745h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.743h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.703h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.397h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.295h) |
| tmp/phase-push309 | 1995 | 1995 | 1 | 2026-12-12T12:43:43+02:00 | 2026-12-12T12:43:43+02:00 | ACTIVE briefed nonzero (<24h, 0.016h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.696h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.695h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.695h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.694h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.907h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.295h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.395h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.705h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status210 no dir at snapshot scan, tmp/phase-release254 no dir at snapshot scan, tmp/phase-health268 no dir at snapshot scan, tmp/phase-assets278 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-hangsynth197, tmp/phase-devsess53, tmp/phase-push309.
Endprobe churn: scan 29 -> census end 29 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS278 sibling audit PRESENT 27256 B at probe (logs 0, scratch False at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 29 excl. own).
Nonzero depth≤2 total 7685514 B; nonzero `du -sb` total
1366832538 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367155369 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.654h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (17.031h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.796h old); touch newest 2026-12-11T19:50:13+02:00 (16.907h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:44:39+02:00. All `du -sb` rc0, no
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
(0 B on either measure
). Nothing deleted this lane.

## Updated reclaim timing spec (no deletion — coordinator decides)

Carried from TMPIMAGE292/TMPIMAGE291/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:44:39+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE292 tokens
(untouched vs TMPIMAGE292); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.699 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.204 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.703 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:44:39+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.699h remaining), 
2026-12-12T21:56:52+02:00 (drivers2, 9.204h remaining), 
2026-12-12T20:26:51+02:00 (pack10, 7.703h remaining).
Live depth≤2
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
status210/release254/hangsynth197/health268/assets278/devsess53/push309/tmpimage293 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE292 hours 7.734/9.239/7.738 at its probe, TMPIMAGE291 hours 7.758/9.262/7.762 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage293.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7685514,
NONZERO_TOTAL_BYTES_DU 1366832538, ALL_PHASE_DU_TOTAL 1367155369,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.699/9.204/7.703,
prior 7.734/9.239/7.738,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status210
tmp/phase-release254 tmp/phase-hangsynth197
tmp/phase-health268 tmp/phase-assets278
tmp/phase-devsess53 tmp/phase-push309
tmp/phase-tmpimage293
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-push309
tmp/phase-assets278 tmp/phase-hangsynth197 tmp/phase-health268
tmp/phase-devsess53 tmp/phase-push309 tmp/phase-status210
tmp/stockxbl/xbl.elf,
delta arithmetic 7685514-7655593=29921,
delta arithmetic 1366832538-1366802617=29921,
delta arithmetic 1367155369-1367125448=29921,
delta arithmetic 29-32=-3,
delta arithmetic 6-7=-1,
delta arithmetic 23-25=-2,
delta arithmetic 11997+1668659+68379+117808+5816676+1995=7685514,
delta arithmetic 430722241+929689528+68379+117808+6232587+1995=1366832538,
delta arithmetic 1366832538+322831=1367155369,
delta arithmetic 1366644356+68379+117808+1995=1366832538,
6674833408, 6387224576,
287608832,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage293-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage293/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage293-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage293-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage293-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage293-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage293.py`,
`logs/phase-tmpimage293-*.log`.
