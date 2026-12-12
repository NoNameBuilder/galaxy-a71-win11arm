# TMPIMAGE234 audit — `tmp/phase-*` census #234 (REPORT ONLY)
Lane TMPIMAGE234. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage234/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage234-*.log`.
Harness: `scripts/test-tmpimage234.py`.
Sources read: `TMPIMAGE233-AUDIT.md` (31 dirs excl. own scan, 6 nonzero
  7650033 B depth≤2 / 1366797057 B du, 25 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 10.700h /
  drivers2 12.204h / pack10 10.704h remaining then at
  2026-12-12T09:44:36+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS221-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 31046 B at probe below, logs 10, scratch ABSENT).
Primary evidence: `logs/phase-tmpimage234-census.log` (probe
 2026-12-12T09:46:09+02:00, cutoff 2026-12-11T09:46:09+02:00;
 end listdir re-check in same log, names/mtimes only, no sizes;
 second endprobe `logs/phase-tmpimage234-endprobe.log`
 2026-12-12T09:46:23+02:00).
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status178 audit ABSENT logs 2 scratch PRESENT;
release198 audit PRESENT 29241 logs 1 scratch PRESENT;
hangsynth161 audit ABSENT logs 1 scratch PRESENT;
health213 audit ABSENT logs 16 scratch PRESENT;
assets221 audit PRESENT 31046 logs 10 scratch ABSENT;
stockready43 audit PRESENT 11598 logs 2 scratch PRESENT;
push273 audit ABSENT logs 1 scratch PRESENT;
tmpimage234 audit ABSENT logs 1 scratch PRESENT;
tmpimage233 audit PRESENT 21385 logs 7 scratch ABSENT.
ACTIVE_NAMES phase-status178 phase-release198 phase-hangsynth161 phase-health213 phase-assets221 phase-stockready43 phase-push273 phase-tmpimage234.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 6 of 7 briefed slots excl. own (phase-status178, phase-release198, phase-hangsynth161, phase-health213, phase-stockready43, phase-push273 present; phase-assets221 no dir at snapshot).
Own `phase-tmpimage234` excluded from counts.
Churn TMPIMAGE233 probe (2026-12-12T09:44:36+02:00) -> this probe scan (2026-12-12T09:46:09+02:00):
`phase-assets220`, `phase-health212`, `phase-push272`, `phase-release197`, `phase-status177` dirs gone vs TMPIMAGE233 census scan;
`phase-hangsynth161`, `phase-health213`, `phase-push273`, `phase-release198`, `phase-status178`, `phase-stockready43` dirs new at census snapshot scan vs TMPIMAGE233 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS221 audit PRESENT 31046 at probe (logs 10, scratch ABSENT; was PRESENT at TMPIMAGE233 probe as ASSETS220 29987); snapshot-or-absent, may churn after probe — snapshot only.
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T09:46:09+02:00 -> 2026-12-12T09:46:09+02:00: dir list 32 -> 32 excl. own (listdir only, no sizes; no change in census log);
second endprobe 2026-12-12T09:46:23+02:00 shows 32 excl. own (phase-assets222 new, phase-stockready43 gone vs scan, health213 audit ABSENT -> PRESENT 22617, stockready43 logs 2 -> 6 scratch ABSENT; volatile churn after probe, snapshot above governs).
Endprobe siblings at census endprobe: dir list 32; sibling audits status178 ABSENT, release198 29241, hangsynth161 ABSENT, health213 ABSENT, assets221 31046, stockready43 11598, push273 ABSENT, tmpimage233 21385 on recheck.
Disk watch: census-live DF_FREE_LIVE 7401811968 at probe
(census log). TMPIMAGE233 probe token 7402692608.
Arithmetic: 7401811968-7402692608=-880640
Arithmetic: 7401615360-7401811968=-196608
Arithmetic: 7401963520-7401811968=151552
Arithmetic: 7397318656-7401615360=-4296704
Arithmetic: 7401811968-7413473280=-11651312
Arithmetic: 7627270-7650033=-22763
Arithmetic: 1366774294-1366797057=-22763
Arithmetic: 1367097125-1367119888=-22763
Arithmetic: 32-31=1
Arithmetic: 7-6=1
Arithmetic: 25-25=0
Arithmetic: 29181+5712=34893
Arithmetic: 2887+3622+5621=12130
Arithmetic: 34893-12130=22763
Arithmetic: 12130-34893=-22763
Arithmetic: 11997+1668659+117808+5816676+2887+3622+5621=7627270
Arithmetic: 430722241+929689528+117808+6232587+2887+3622+5621=1366774294
Arithmetic: 1366774294+322831=1367097125
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE233 probe by -880640 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7401811968 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 32
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7627270
- NONZERO_TOTAL_BYTES_DU 1366774294
- ALL_PHASE_DU_TOTAL 1367097125
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7401811968
- DF_FREE_END 7401615360

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-233 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage234` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status178/release198/hangsynth161/health213/assets221/stockready43/push273 + own — tmp/phase-status178 tmp/phase-release198 tmp/phase-hangsynth161 tmp/phase-health213 tmp/phase-assets221 tmp/phase-stockready43 tmp/phase-push273 tmp/phase-tmpimage234 — 6 of 7 briefed present at snapshot scan: status178, release198, hangsynth161, health213, stockready43, push273);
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

## Delta vs TMPIMAGE233

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE233:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE233 census scan: `phase-assets220`, `phase-health212`, `phase-push272`, `phase-release197`, `phase-status177`.
New at census snapshot scan: `phase-hangsynth161`, `phase-health213`, `phase-push273`, `phase-release198`, `phase-status178`, `phase-stockready43`.
Phase dirs excl. own 31 -> 32 (1; +6 new (hangsynth161, health213, push273, release198, status178, stockready43) -5 gone (assets220, health212, push272, release197, status177) = 1; scan snapshot 32, census end 32, second endprobe 32).
Depth≤2 nonzero total 7650033 -> 7627270 (-22763; new nonzero +12130 (push273 2887, release198 3622, status178 5621),
gone nonzero -34893 (assets220 29181, status177 5712),
gone zero -3 dirs (health212, push272, release197),
new zero +3 dirs (hangsynth161, health213, stockready43),
guard/ipa/muperfect delta 0,
net -22763).
Arithmetic: 7627270-7650033=-22763
Arithmetic: 1366774294-1366797057=-22763
Arithmetic: 1367097125-1367119888=-22763
Arithmetic: 32-31=1
Arithmetic: 7-6=1
Arithmetic: 25-25=0
DU nonzero total 1366797057 -> 1366774294 (-22763). All-phase du
total 1367119888 -> 1367097125 (-22763). Zero count 25 -> 25
(depth≤2; gone zero health212/push272/release197, new zero hangsynth161/health213/stockready43, new nonzero push273/release198/status178, gone nonzero assets220/status177).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS221 audit PRESENT 31046 at probe, logs 10, scratch ABSENT at census snapshot; snapshot-or-absent recorded, sibling may churn after (endprobe2 logs 10, scratch ABSENT, dir absent, but phase-assets222 new). TMPIMAGE233 audit PRESENT at probe (21385 B, logs 7, scratch ABSENT). Status178 audit ABSENT, release198 PRESENT 29241, stockready43 PRESENT 11598 at probe; hangsynth161 ABSENT, health213 ABSENT, push273 ABSENT at probe. No endprobe-added dirs in scan snapshot (32); census end 32, second endprobe 32.
Briefed-ACTIVE absent dirs at scan: tmp/phase-assets221 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status178, tmp/phase-release198, tmp/phase-hangsynth161, tmp/phase-health213, tmp/phase-stockready43, tmp/phase-push273.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T09:46:09+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.501h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 2.569h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.870h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.117h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.806h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 12.180h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 10.674h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.776h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.775h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.775h) |
| tmp/phase-hangsynth161 | 0 | 0 | 0 | 2026-12-12T09:45:41+02:00 | 2026-12-12T09:45:41+02:00 | ZERO (ACTIVE briefed <24h, 0.008h) |
| tmp/phase-health213 | 0 | 0 | 0 | 2026-12-12T09:45:37+02:00 | 2026-12-12T09:45:37+02:00 | ZERO (ACTIVE briefed <24h, 0.009h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.774h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 14.056h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.769h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.770h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 10.768h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 10.678h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.422h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.320h) |
| tmp/phase-push273 | 2887 | 2887 | 2 | 2026-12-12T09:45:57+02:00 | 2026-12-12T09:45:57+02:00 | ACTIVE briefed nonzero (<24h, 0.003h) |
| tmp/phase-release198 | 3622 | 3622 | 1 | 2026-12-12T09:45:40+02:00 | 2026-12-12T09:45:40+02:00 | ACTIVE briefed nonzero (<24h, 0.008h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.720h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.720h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.720h) |
| tmp/phase-status178 | 5621 | 5621 | 1 | 2026-12-12T09:45:51+02:00 | 2026-12-12T09:45:51+02:00 | ACTIVE briefed nonzero (<24h, 0.005h) |
| tmp/phase-stockready43 | 0 | 0 | 0 | 2026-12-12T09:46:08+02:00 | 2026-12-12T09:46:08+02:00 | ZERO (ACTIVE briefed <24h, 0.000h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.719h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.932h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.320h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.420h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.730h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-assets221 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status178, tmp/phase-release198, tmp/phase-hangsynth161, tmp/phase-health213, tmp/phase-stockready43, tmp/phase-push273.
Endprobe churn: scan 32 -> census end 32 (no change), second endprobe 32 excl. own at 09:46:23 (assets222 new, stockready43 gone vs scan, volatile).
ASSETS221 sibling audit PRESENT 31046 at probe (logs 10, scratch ABSENT at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 32 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
 6 of 7 briefed slots excl. own at snapshot scan; census end 32 excl. own, second endprobe 32).
Nonzero depth≤2 total 7627270 B; nonzero `du -sb` total
1366774294 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367097125 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (14.679h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (14.056h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(11.821h old); touch newest 2026-12-11T19:50:13+02:00 (13.932h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T09:46:09+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE233/TMPIMAGE232/TMPRECLAIM1, re-timed live
at probe 2026-12-12T09:46:09+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE233 tokens
(untouched vs TMPIMAGE233); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.
Second-endprobe remaining at 2026-12-12T09:46:23+02:00:
fd10 10.670h, drivers2 12.175h, pack10 10.674h (endprobe log).

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 10.674 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 12.180 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 10.678 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T09:46:09+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 10.674h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 12.180h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 10.678h remaining). Live depth≤2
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
status178/release198/hangsynth161/health213/assets221/stockready43/push273/tmpimage234 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE233 hours 10.700/12.204/10.704 at its probe, TMPIMAGE232 hours 10.732/12.236/10.736 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage234.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 32, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7627270,
NONZERO_TOTAL_BYTES_DU 1366774294, ALL_PHASE_DU_TOTAL 1367097125,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 10.674/12.180/10.678,
prior 10.700/12.204/10.704,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status178
tmp/phase-release198 tmp/phase-hangsynth161
tmp/phase-health213 tmp/phase-assets221
tmp/phase-stockready43 tmp/phase-push273
tmp/phase-tmpimage234
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets221
tmp/phase-status178
tmp/stockxbl/xbl.elf,
delta arithmetic 7627270-7650033=-22763,
1366774294-1366797057=-22763, 1367097125-1367119888=-22763,
32-31=1, 7-6=1, 25-25=0,
7401811968, 7402692608,
-880640, 22763, 21385, 14.679, 14.056, 13.932, 11.821,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage234-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage234/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage234-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage234-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage234-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage234-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage234.py`,
`logs/phase-tmpimage234-*.log`.
