# TMPIMAGE235 audit — `tmp/phase-*` census #235 (REPORT ONLY)
Lane TMPIMAGE235. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage235/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage235-*.log`.
Harness: `scripts/test-tmpimage235.py`.
Sources read: `TMPIMAGE234-AUDIT.md` (32 dirs excl. own scan, 7 nonzero
  7627270 B depth≤2 / 1366774294 B du, 25 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 10.674h /
  drivers2 12.180h / pack10 10.678h remaining then at
  2026-12-12T09:46:09+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS222-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 31795 B at probe below, logs 10, scratch ABSENT).
Primary evidence: `logs/phase-tmpimage235-census.log` (probe
 2026-12-12T09:47:41+02:00, cutoff 2026-12-11T09:47:41+02:00;
 end listdir re-check in same log, names/mtimes only, no sizes;
 second endprobe `logs/phase-tmpimage235-endprobe.log`
 2026-12-12T09:48:01+02:00).
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status178 audit PRESENT 53344 logs 2 scratch PRESENT;
release199 audit PRESENT 31414 logs 0 scratch ABSENT;
hangsynth161 audit ABSENT logs 2 scratch ABSENT;
health214 audit PRESENT 20926 logs 14 scratch PRESENT;
assets222 audit PRESENT 31795 logs 10 scratch ABSENT;
stocksess41 audit PRESENT 14526 logs 6 scratch ABSENT;
push273 audit ABSENT logs 5 scratch PRESENT;
tmpimage235 audit ABSENT logs 1 scratch PRESENT;
tmpimage234 audit PRESENT 22178 logs 7 scratch ABSENT.
ACTIVE_NAMES phase-status178 phase-release199 phase-hangsynth161 phase-health214 phase-assets222 phase-stocksess41 phase-push273 phase-tmpimage235.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 3 of 7 briefed slots excl. own (phase-status178, phase-health214, phase-push273 present; phase-release199, phase-hangsynth161, phase-assets222, phase-stocksess41 no dir at snapshot).
Own `phase-tmpimage235` excluded from counts.
Churn TMPIMAGE234 probe (2026-12-12T09:46:09+02:00) -> this probe scan (2026-12-12T09:47:41+02:00):
`phase-hangsynth161`, `phase-health213`, `phase-release198`, `phase-stockready43` dirs gone vs TMPIMAGE234 census scan;
`phase-health214` dir new at census snapshot scan vs TMPIMAGE234 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS222 audit PRESENT 31795 at probe (logs 10, scratch ABSENT; was PRESENT at TMPIMAGE234 probe as ASSETS221 31046); snapshot-or-absent, may churn after probe — snapshot only.
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T09:47:41+02:00 -> 2026-12-12T09:47:42+02:00: dir list 29 -> 29 excl. own (listdir only, no sizes; no change in census log);
second endprobe 2026-12-12T09:48:01+02:00 shows 28 excl. own (phase-assets223 new, phase-health214 gone, phase-push273 gone vs scan, health214 audit 20926 -> PRESENT 21114 logs 14 -> 15 scratch ABSENT, push273 audit ABSENT -> PRESENT 4499 logs 5 -> 7 scratch ABSENT, release199 logs 0 -> 4; volatile churn after probe, snapshot above governs).
Endprobe siblings at census endprobe: dir list 29; sibling audits status178 53344, release199 31414, hangsynth161 ABSENT, health214 20926, assets222 31795, stocksess41 14526, push273 ABSENT, tmpimage234 22178 on recheck.
Disk watch: census-live DF_FREE_LIVE 7396134912 at probe
(census log). TMPIMAGE234 probe token 7401811968.
Arithmetic: 7396134912-7401811968=-5677056
Arithmetic: 7396417536-7396134912=282624
Arithmetic: 7398973440-7396417536=2555904
Arithmetic: 7398973440-7396134912=2838528
Arithmetic: 7396417536-7401615360=-5197824
Arithmetic: 7396134912-7397789696=-1654784
Arithmetic: 7626594-7627270=-676
Arithmetic: 1366773618-1366774294=-676
Arithmetic: 1367096449-1367097125=-676
Arithmetic: 29-32=-3
Arithmetic: 7-7=0
Arithmetic: 22-25=-3
Arithmetic: 4057-2887=1170
Arithmetic: 1776+1170=2946
Arithmetic: 2946-3622=-676
Arithmetic: 3622-2946=676
Arithmetic: 11997+1668659+1776+117808+5816676+4057+5621=7626594
Arithmetic: 430722241+929689528+1776+117808+6232587+4057+5621=1366773618
Arithmetic: 1366773618+322831=1367096449
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE234 probe by -5677056 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7396134912 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7626594
- NONZERO_TOTAL_BYTES_DU 1366773618
- ALL_PHASE_DU_TOTAL 1367096449
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7396134912
- DF_FREE_END 7396417536
- DF_FREE_ENDPROBE2 7398973440

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-234 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage235` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status178/release199/hangsynth161/health214/assets222/stocksess41/push273 + own — tmp/phase-status178 tmp/phase-release199 tmp/phase-hangsynth161 tmp/phase-health214 tmp/phase-assets222 tmp/phase-stocksess41 tmp/phase-push273 tmp/phase-tmpimage235 — 3 of 7 briefed present at snapshot scan: status178, health214, push273);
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

## Delta vs TMPIMAGE234

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE234:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE234 census scan: `phase-hangsynth161`, `phase-health213`, `phase-release198`, `phase-stockready43`.
New at census snapshot scan: `phase-health214`.
Phase dirs excl. own 32 -> 29 (-3; +1 new (health214) -4 gone (hangsynth161, health213, release198, stockready43) = -3; scan snapshot 29, census end 29, second endprobe 28).
Depth≤2 nonzero total 7627270 -> 7626594 (-676; new nonzero +1776 (health214 1776),
grew nonzero +1170 (push273 2887 -> 4057),
gone nonzero -3622 (release198 3622),
gone zero -3 dirs (hangsynth161, health213, stockready43),
new zero +0 dirs,
guard/ipa/muperfect/status178 delta 0,
net -676).
Arithmetic: 7626594-7627270=-676
Arithmetic: 1366773618-1366774294=-676
Arithmetic: 1367096449-1367097125=-676
Arithmetic: 29-32=-3
Arithmetic: 7-7=0
Arithmetic: 22-25=-3
DU nonzero total 1366774294 -> 1366773618 (-676). All-phase du
total 1367097125 -> 1367096449 (-676). Zero count 25 -> 22
(depth≤2; gone zero hangsynth161/health213/stockready43, new zero none, new nonzero health214, gone nonzero release198, grew nonzero push273).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS222 audit PRESENT 31795 at probe, logs 10, scratch ABSENT at census snapshot; snapshot-or-absent recorded, sibling may churn after (endprobe2 logs 10, scratch ABSENT, dir absent, but phase-assets223 new). TMPIMAGE234 audit PRESENT at probe (22178 B, logs 7, scratch ABSENT). Status178 audit PRESENT 53344, release199 PRESENT 31414, health214 PRESENT 20926 at probe; hangsynth161 ABSENT, push273 ABSENT at probe. No endprobe-added dirs in scan snapshot (29); census end 29, second endprobe 28.
Briefed-ACTIVE absent dirs at scan: tmp/phase-release199, tmp/phase-hangsynth161, tmp/phase-assets222, tmp/phase-stocksess41 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status178, tmp/phase-health214, tmp/phase-push273.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T09:47:41+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.526h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 2.595h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.896h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.143h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.832h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 12.153h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 10.649h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.802h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.801h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.800h) |
| tmp/phase-health214 | 1776 | 1776 | 1 | 2026-12-12T09:47:01+02:00 | 2026-12-12T09:47:01+02:00 | ACTIVE briefed nonzero (<24h, 0.011h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.800h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 14.082h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.794h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.796h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 10.794h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 10.653h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.447h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.345h) |
| tmp/phase-push273 | 4057 | 4057 | 3 | 2026-12-12T09:47:06+02:00 | 2026-12-12T09:47:06+02:00 | ACTIVE briefed nonzero (<24h, 0.010h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.746h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.746h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.746h) |
| tmp/phase-status178 | 5621 | 5621 | 1 | 2026-12-12T09:45:51+02:00 | 2026-12-12T09:45:51+02:00 | ACTIVE briefed nonzero (<24h, 0.031h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.745h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.958h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.345h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.446h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.755h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release199, tmp/phase-hangsynth161, tmp/phase-assets222, tmp/phase-stocksess41 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status178, tmp/phase-health214, tmp/phase-push273.
Endprobe churn: scan 29 -> census end 29 (no change), second endprobe 28 excl. own at 09:48:01 (assets223 new, health214 gone, push273 gone vs scan, volatile).
ASSETS222 sibling audit PRESENT 31795 at probe (logs 10, scratch ABSENT at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
 3 of 7 briefed slots excl. own at snapshot scan; census end 29 excl. own, second endprobe 28).
Nonzero depth≤2 total 7626594 B; nonzero `du -sb` total
1366773618 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367096449 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (14.704h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (14.082h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(11.847h old); touch newest 2026-12-11T19:50:13+02:00 (13.958h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T09:47:41+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE234/TMPIMAGE233/TMPRECLAIM1, re-timed live
at probe 2026-12-12T09:47:41+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE234 tokens
(untouched vs TMPIMAGE234); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.
Second-endprobe remaining at 2026-12-12T09:48:01+02:00:
fd10 10.643h, drivers2 12.147h, pack10 10.647h (endprobe log).

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 10.649 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 12.153 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 10.653 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T09:47:41+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 10.649h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 12.153h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 10.653h remaining). Live depth≤2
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
status178/release199/hangsynth161/health214/assets222/stocksess41/push273/tmpimage235 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE234 hours 10.674/12.180/10.678 at its probe, TMPIMAGE233 hours 10.700/12.204/10.704 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage235.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7626594,
NONZERO_TOTAL_BYTES_DU 1366773618, ALL_PHASE_DU_TOTAL 1367096449,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 10.649/12.153/10.653,
prior 10.674/12.180/10.678,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status178
tmp/phase-release199 tmp/phase-hangsynth161
tmp/phase-health214 tmp/phase-assets222
tmp/phase-stocksess41 tmp/phase-push273
tmp/phase-tmpimage235
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets222
tmp/phase-status178 tmp/phase-assets223
tmp/stockxbl/xbl.elf,
delta arithmetic 7626594-7627270=-676,
1366773618-1366774294=-676, 1367096449-1367097125=-676,
29-32=-3, 7-7=0, 22-25=-3,
7396134912, 7401811968,
-5677056, 676, 22178, 14.704, 14.082, 13.958, 11.847,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage235-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage235/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage235-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage235-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage235-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage235-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage235.py`,
`logs/phase-tmpimage235-*.log`.
