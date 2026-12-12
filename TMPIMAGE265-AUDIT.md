# TMPIMAGE265 audit — `tmp/phase-*` census #265 (REPORT ONLY)
Lane TMPIMAGE265. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage265/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage265-*.log`.
Harness: `scripts/test-tmpimage265.py`.
Sources read: `TMPIMAGE264-AUDIT.md` (30 dirs excl. own scan, 7 nonzero
  7635145 B depth≤2 / 1366782169 B du, 23 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 9.666h /
  drivers2 11.170h / pack10 9.670h remaining then at
  2026-12-12T10:46:40+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS253-AUDIT.md` sibling
  snapshot-or-absent (ABSENT at probe below, logs 4, scratch True).
Primary evidence: `logs/phase-tmpimage265-census.log` (probe
  2026-12-12T10:50:43+02:00, cutoff 2026-12-11T10:50:43+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
  logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status195 audit PRESENT 60003 logs 2 scratch True;
release227 audit PRESENT 29531 logs 0 scratch False;
hangsynth180 audit ABSENT logs 1 scratch True;
health244 audit ABSENT logs 15 scratch True;
assets253 audit ABSENT logs 4 scratch True;
photorec45 audit PRESENT 12482 logs 6 scratch False;
push293 audit ABSENT logs 0 scratch True;
tmpimage265 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-assets253 phase-hangsynth180 phase-health244 phase-photorec45 phase-push293 phase-release227 phase-status195 phase-tmpimage265.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 5 of 7 briefed slots excl. own (phase-assets253, phase-hangsynth180, phase-health244, phase-push293, phase-status195 present; phase-photorec45, phase-release227 no dir at snapshot).
Own `phase-tmpimage265` excluded from counts.
Churn TMPIMAGE264 probe (2026-12-12T10:46:40+02:00) -> this probe scan (2026-12-12T10:50:43+02:00):
`phase-assets253`, `phase-health244`, `phase-push293`, `phase-status195` dirs new at census snapshot scan vs TMPIMAGE264 census scan;
`phase-assets252`, `phase-push292`, `phase-status194` dirs gone vs TMPIMAGE264 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS253 audit ABSENT at probe (logs 4, scratch True); sibling snapshot-or-absent recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 31 -> 31 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 7026618368 at probe
(census log). TMPIMAGE264 probe token 7042039808.
Arithmetic: 7759021-7635145=123876
Arithmetic: 1366906045-1366782169=123876
Arithmetic: 1367228876-1367105000=123876
Arithmetic: 31-30=1
Arithmetic: 7-7=0
Arithmetic: 24-23=1
Arithmetic: 123876-0=123876
Arithmetic: 1668659+11997+5816676+117808+2767+134228+6886=7759021
Arithmetic: 430722241+929689528+6232587+117808+2767+134228+6886=1366906045
Arithmetic: 1366906045+322831=1367228876
Arithmetic: 2767+6886=9653
Arithmetic: 3422+3868=7290
Arithmetic: 134228-12715=121513
Arithmetic: 9653+121513-7290=123876
Arithmetic: 7026618368-7042039808=-15421440
Arithmetic: 7026614272-7026618368=-4096
Arithmetic: 7026618368-7042031616=-15413248
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE264 probe by -15421440 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7026618368 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7759021
- NONZERO_TOTAL_BYTES_DU 1366906045
- ALL_PHASE_DU_TOTAL 1367228876
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7026618368
- DF_FREE_END 7026614272

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-264 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage265` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status195/release227/hangsynth180/health244/assets253/photorec45/push293 + own — tmp/phase-status195 tmp/phase-release227 tmp/phase-hangsynth180 tmp/phase-health244 tmp/phase-assets253 tmp/phase-photorec45 tmp/phase-push293 tmp/phase-tmpimage265 — 5 of 7 briefed present at snapshot scan: assets253, hangsynth180, health244, push293, status195);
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

## Delta vs TMPIMAGE264

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE264:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets253` (2767 nonzero), `phase-health244` (0 zero), `phase-push293` (0 zero), `phase-status195` (6886 nonzero). Gone vs TMPIMAGE264 census scan: `phase-assets252` (3422 nonzero), `phase-push292` (3868 nonzero), `phase-status194` (0 zero).
Phase dirs excl. own 30 -> 31 (+1; +4 new (assets253, health244, push293, status195) -3 gone (assets252, push292, status194) = +1; scan snapshot 31, census end 31).
Depth≤2 nonzero total 7635145 -> 7759021 (+123876; assets253 0 -> 2767 (+2767),
status195 0 -> 6886 (+6886),
hangsynth180 12715 -> 134228 (+121513),
gone assets252 -3422, push292 -3868, status194 -0,
new zero +2 dir (health244, push293), new nonzero +2 dir (assets253, status195),
gone zero -1 dir, gone nonzero -2 dir, net zero +1, net nonzero 0,
guard/ipa/muperfect delta 0,
net +123876).
DU nonzero total 1366782169 -> 1366906045 (+123876). All-phase du
total 1367105000 -> 1367228876 (+123876). Zero count 23 -> 24
(depth≤2; new zero health244/push293, gone zero status194, assets253/status195 new nonzero, gone nonzero assets252/push292).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS253 audit ABSENT at probe (logs 4, scratch True at census snapshot); snapshot-or-absent recorded, sibling may churn after. TMPIMAGE264 audit PRESENT (see prior census). Status195 audit PRESENT at probe (60003, logs 2, scratch True); release227 PRESENT at probe (29531, logs 0, scratch False); hangsynth180 ABSENT at probe (logs 1, scratch True); health244 ABSENT at probe (logs 15, scratch True), assets253 ABSENT at probe (logs 4, scratch True); photorec45 PRESENT at probe (12482, logs 6, scratch False); push293 ABSENT at probe (logs 0, scratch True). Endprobe churn 0 (31 -> 31).
Briefed-ACTIVE absent dirs at scan: tmp/phase-release227, tmp/phase-photorec45 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets253, tmp/phase-hangsynth180, tmp/phase-health244, tmp/phase-push293, tmp/phase-status195.
Guard trio fd10/drivers2/pack10 remaining then 9.666/11.170/9.670 at TMPIMAGE264 probe -> now 9.598/11.102/9.602 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T10:50:43+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.577h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 3.645h) |
| tmp/phase-assets253 | 2767 | 2767 | 1 | 2026-12-12T10:50:27+02:00 | 2026-12-12T10:50:27+02:00 | ACTIVE briefed (<24h, 0.005h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.946h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.194h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.882h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 11.102h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 9.598h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.852h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.852h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.851h) |
| tmp/phase-hangsynth180 | 134228 | 134228 | 15 | 2026-12-12T10:50:11+02:00 | 2026-12-12T10:50:11+02:00 | ACTIVE briefed (<24h, 0.009h) |
| tmp/phase-health244 | 0 | 0 | 0 | 2026-12-12T10:50:05+02:00 | 2026-12-12T10:50:05+02:00 | ZERO (ACTIVE briefed <24h, 0.011h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.851h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 15.132h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.845h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.846h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 11.844h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 9.602h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.498h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.396h) |
| tmp/phase-push293 | 0 | 0 | 0 | 2026-12-12T10:50:25+02:00 | 2026-12-12T10:50:25+02:00 | ZERO (ACTIVE briefed <24h, 0.005h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.797h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.797h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.796h) |
| tmp/phase-status195 | 6886 | 6886 | 1 | 2026-12-12T10:49:56+02:00 | 2026-12-12T10:49:56+02:00 | ACTIVE briefed (<24h, 0.013h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.796h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.009h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.396h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.496h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.806h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release227, tmp/phase-photorec45 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets253, tmp/phase-hangsynth180, tmp/phase-health244, tmp/phase-push293, tmp/phase-status195.
Endprobe churn: scan 31 -> census end 31 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS253 sibling audit ABSENT at probe (logs 4, scratch True at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 5 of 7 briefed slots excl. own at snapshot scan; census end 31 excl. own).
Nonzero depth≤2 total 7759021 B; nonzero `du -sb` total
1366906045 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367228876 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (15.755h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (15.132h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(12.898h old); touch newest 2026-12-11T19:50:13+02:00 (15.009h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T10:50:43+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE264/TMPIMAGE263/TMPRECLAIM1, re-timed live
at probe 2026-12-12T10:50:43+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE264 tokens
(untouched vs TMPIMAGE264); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 9.598 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 11.102 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 9.602 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T10:50:43+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 9.598h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 11.102h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 9.602h remaining). Live depth≤2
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
status195/release227/hangsynth180/health244/assets253/photorec45/push293/tmpimage265 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE264 hours 9.666/11.170/9.670 at its probe, TMPIMAGE263 hours 9.696/11.201/9.700 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage265.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7759021,
NONZERO_TOTAL_BYTES_DU 1366906045, ALL_PHASE_DU_TOTAL 1367228876,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 9.598/11.102/9.602,
prior 9.666/11.170/9.670,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status195
tmp/phase-release227 tmp/phase-hangsynth180
tmp/phase-health244 tmp/phase-assets253
tmp/phase-photorec45 tmp/phase-push293
tmp/phase-tmpimage265
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7759021-7635145=123876,
1366906045-1366782169=123876, 1367228876-1367105000=123876,
31-30=1, 7-7=0, 24-23=1,
7026618368, 7042039808,
-15421440, -4096, -15413248, 123876,
60003, 29531, 12482, 15.755, 15.132, 15.009, 12.898,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage265-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage265/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage265-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage265-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage265-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage265-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage265.py`,
`logs/phase-tmpimage265-*.log`.
