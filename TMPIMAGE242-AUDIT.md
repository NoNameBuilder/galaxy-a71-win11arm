# TMPIMAGE242 audit — `tmp/phase-*` census #242 (REPORT ONLY)
Lane TMPIMAGE242. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage242/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage242-*.log`.
Harness: `scripts/test-tmpimage242.py`.
Sources read: `TMPIMAGE241-AUDIT.md` (29 dirs excl. own scan, 7 nonzero
  7706397 B depth≤2 / 1366853421 B du, 22 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 10.416h /
  drivers2 11.920h / pack10 10.420h remaining then at
  2026-12-12T10:01:39+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS232-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 34986 at probe below, logs 4, scratch PRESENT).
Primary evidence: `logs/phase-tmpimage242-census.log` (probe
 2026-12-12T10:04:49+02:00, cutoff 2026-12-11T10:04:49+02:00;
 end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status181 audit 61197 logs 6 scratch ABSENT;
release205 audit 30578 logs 6 scratch ABSENT;
hangsynth166 audit ABSENT logs 3 scratch ABSENT;
health222 audit 21725 logs 16 scratch PRESENT;
assets232 audit 34986 logs 4 scratch PRESENT;
photorec40 audit 12337 logs 6 scratch ABSENT;
push278 audit 4223 logs 8 scratch ABSENT;
tmpimage242 audit ABSENT logs 1 scratch PRESENT;
tmpimage241 audit 20139 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status181 phase-release205 phase-hangsynth166 phase-health222 phase-assets232 phase-photorec40 phase-push278 phase-tmpimage242.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 2 of 7 briefed slots excl. own (phase-health222, phase-assets232 present; phase-status181, phase-release205, phase-hangsynth166, phase-photorec40, phase-push278 no dir at snapshot).
Own `phase-tmpimage242` excluded from counts.
Churn TMPIMAGE241 probe (2026-12-12T10:01:39+02:00) -> this probe scan (2026-12-12T10:04:49+02:00):
`phase-health221`, `phase-push278`, `phase-status181` dirs gone vs TMPIMAGE241 census scan;
`phase-assets232`, `phase-health222`, `phase-push279` dirs new at census snapshot scan vs TMPIMAGE241 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS232 audit PRESENT 34986 at probe (logs 4, scratch PRESENT; snapshot only, may churn after probe).
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 29 -> 30 excl. own (listdir only, no sizes; `tmp/phase-release206` added by end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 7350923264 at probe
(census log). TMPIMAGE241 probe token 7354912768.
Arithmetic: 7350923264-7354912768=-3989504
Arithmetic: 7350382592-7354912768=-4530176
Arithmetic: 7350382592-7358038016=-7655424
Arithmetic: 7350382592-7350923264=-540672
Arithmetic: 7644598-7706397=-61799
Arithmetic: 1366791622-1366853421=-61799
Arithmetic: 1367114453-1367176252=-61799
Arithmetic: 29-29=0
Arithmetic: 5-7=-2
Arithmetic: 24-22=2
Arithmetic: 29458-91257=-61799
Arithmetic: 23437+1641+66179=91257
Arithmetic: 11997+1668659+29458+117808+5816676=7644598
Arithmetic: 430722241+929689528+29458+117808+6232587=1366791622
Arithmetic: 1366791622+322831=1367114453
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE241 probe by -3989504 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7350923264 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7644598
- NONZERO_TOTAL_BYTES_DU 1366791622
- ALL_PHASE_DU_TOTAL 1367114453
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7350923264
- DF_FREE_END 7350382592

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-241 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage242` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status181/release205/hangsynth166/health222/assets232/photorec40/push278 + own — tmp/phase-status181 tmp/phase-release205 tmp/phase-hangsynth166 tmp/phase-health222 tmp/phase-assets232 tmp/phase-photorec40 tmp/phase-push278 tmp/phase-tmpimage242 — 2 of 7 briefed present at snapshot scan: health222, assets232);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-push279).

## Delta vs TMPIMAGE241

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE241:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE241 census scan: `phase-health221`, `phase-push278`, `phase-status181`.
New at census snapshot scan: `phase-assets232`, `phase-health222`, `phase-push279`.
Phase dirs excl. own 29 -> 29 (+0; +3 new (assets232, health222, push279) -3 gone (health221, push278, status181) = +0; scan snapshot 29, census end 30).
Depth≤2 nonzero total 7706397 -> 7644598 (-61799; new nonzero +29458 (assets232 29458),
gone nonzero -91257 (health221 23437 + push278 1641 + status181 66179),
new zero +2 dirs (health222, push279),
gone zero +0 dirs,
guard/ipa/muperfect delta 0,
net -61799).
Arithmetic: 7644598-7706397=-61799
Arithmetic: 1366791622-1366853421=-61799
Arithmetic: 1367114453-1367176252=-61799
Arithmetic: 29-29=0
Arithmetic: 5-7=-2
Arithmetic: 24-22=2
DU nonzero total 1366853421 -> 1366791622 (-61799). All-phase du
total 1367176252 -> 1367114453 (-61799). Zero count 22 -> 24
(depth≤2; gone nonzero health221/push278/status181, new nonzero assets232, new zero health222/push279).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS232 audit PRESENT 34986 at probe, logs 4, scratch PRESENT at census snapshot; snapshot-or-absent recorded, sibling may churn after. TMPIMAGE241 audit PRESENT at probe (20139 B, logs 6, scratch ABSENT). Status181 audit PRESENT 61197, release205 PRESENT 30578, health222 PRESENT 21725, photorec40 PRESENT 12337, push278 PRESENT 4223 at probe; hangsynth166 ABSENT at probe; assets232 PRESENT at probe. Endprobe-added dir in scan snapshot (29 -> end 30: phase-release206).
Briefed-ACTIVE absent dirs at scan: tmp/phase-status181, tmp/phase-release205, tmp/phase-hangsynth166, tmp/phase-photorec40, tmp/phase-push278 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-health222, tmp/phase-assets232.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T10:04:49+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.812h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 2.880h) |
| tmp/phase-assets232 | 29458 | 29458 | 3 | 2026-12-12T10:04:12+02:00 | 2026-12-12T10:04:12+02:00 | ACTIVE briefed nonzero (<24h, 0.010h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.181h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.429h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.117h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 11.867h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 10.363h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.087h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.087h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.086h) |
| tmp/phase-health222 | 0 | 0 | 0 | 2026-12-12T10:02:00+02:00 | 2026-12-12T10:02:00+02:00 | ZERO (ACTIVE briefed zero <24h, 0.047h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.086h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 14.367h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.080h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.081h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 11.079h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 10.367h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.733h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.631h) |
| tmp/phase-push279 | 0 | 0 | 0 | 2026-12-12T10:04:28+02:00 | 2026-12-12T10:04:28+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.006h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.031h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.031h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.031h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.030h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.243h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.631h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.731h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.041h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status181, tmp/phase-release205, tmp/phase-hangsynth166, tmp/phase-photorec40, tmp/phase-push278 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-health222, tmp/phase-assets232.
Endprobe churn: scan 29 -> census end 30 (`tmp/phase-release206` added at end re-check; snapshot table above is scan counts).
ASSETS232 sibling audit PRESENT 34986 at probe (logs 4, scratch PRESENT at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 2 of 7 briefed slots excl. own at snapshot scan; census end 30 excl. own).
Nonzero depth≤2 total 7644598 B; nonzero `du -sb` total
1366791622 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367114453 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (14.990h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (14.367h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(12.132h old); touch newest 2026-12-11T19:50:13+02:00 (14.243h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T10:04:49+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE241/TMPIMAGE240/TMPRECLAIM1, re-timed live
at probe 2026-12-12T10:04:49+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE241 tokens
(untouched vs TMPIMAGE241); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 10.363 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 11.867 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 10.367 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T10:04:49+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 10.363h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 11.867h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 10.367h remaining). Live depth≤2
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
status181/release205/hangsynth166/health222/assets232/photorec40/push278/tmpimage242 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE241 hours 10.416/11.920/10.420 at its probe, TMPIMAGE240 hours 10.491/11.995/10.495 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage242.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7644598,
NONZERO_TOTAL_BYTES_DU 1366791622, ALL_PHASE_DU_TOTAL 1367114453,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 10.363/11.867/10.367,
prior 10.416/11.920/10.420,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status181
tmp/phase-release205 tmp/phase-hangsynth166
tmp/phase-health222 tmp/phase-assets232
tmp/phase-photorec40 tmp/phase-push278
tmp/phase-tmpimage242
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health222
tmp/phase-push279 tmp/phase-health221
tmp/phase-push278 tmp/phase-status181
tmp/stockxbl/xbl.elf,
delta arithmetic 7644598-7706397=-61799,
1366791622-1366853421=-61799, 1367114453-1367176252=-61799,
29-29=0, 5-7=-2, 24-22=2,
7350923264, 7354912768, 7350382592, 7358038016,
-3989504, -4530176, -7655424, -540672, -61799, 29458, 91257, 23437, 1641, 66179, 20139, 61197, 30578, 21725, 34986, 12337, 4223, 14.990, 14.367, 14.243, 12.132,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage242-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage242/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage242-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage242-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage242-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage242-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage242.py`,
`logs/phase-tmpimage242-*.log`.
