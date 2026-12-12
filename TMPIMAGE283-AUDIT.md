# TMPIMAGE283 audit — `tmp/phase-*` census #283 (REPORT ONLY)
Lane TMPIMAGE283. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage283/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage283-*.log`.
Harness: `scripts/test-tmpimage283.py`.
Sources read: `TMPIMAGE282-AUDIT.md` (27 dirs excl. own scan, 5 nonzero
7621831 predecessor token 7621831 B depth≤2 / 1366768855 B du,
22 zero, stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 8.057h /
drivers2 9.561h / pack10 8.061h remaining then at
2026-12-12T12:23:12+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6642286592 at TMPIMAGE282), `ASSETS269-AUDIT.md` sibling
snapshot-or-absent PRESENT 25443 at probe below (logs 10, scratch False).
Primary evidence: `logs/phase-tmpimage283-census.log` (probe
2026-12-12T12:25:39+02:00, cutoff 2026-12-11T12:25:39+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status205 audit PRESENT 57889 logs 3 scratch True;
release245 audit PRESENT 30247 logs 1 scratch True;
hangsynth192 audit ABSENT logs 1 scratch True;
health260 audit PRESENT 17746 logs 19 scratch False;
assets269 audit PRESENT 25443 logs 10 scratch False;
devsess51 audit PRESENT 21298 logs 7 scratch False;
push304 audit ABSENT logs 0 scratch True;
tmpimage283 audit ABSENT logs 1 scratch True (own census log at probe).
ACTIVE_NAMES phase-status205 phase-release245 phase-hangsynth192 phase-health260 phase-assets269 phase-devsess51 phase-push304 phase-tmpimage283.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed slots excl. own (phase-status205, phase-release245, phase-hangsynth192, phase-push304 present; phase-health260, phase-assets269, phase-devsess51 no dir at snapshot).
Own `phase-tmpimage283` excluded from counts.
Churn TMPIMAGE282 probe (2026-12-12T12:23:12+02:00) -> this probe scan (2026-12-12T12:25:39+02:00):
`phase-assets270`, `phase-hangsynth192`, `phase-photorec49`, `phase-push304`, `phase-release245` dirs new at census snapshot scan vs TMPIMAGE282 census scan;
no dirs gone vs TMPIMAGE282 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS269 audit PRESENT 25443 at probe (logs 10, scratch False); sibling snapshot recorded (present at probe, was ABSENT at ASSETS269 start+end+endprobe snapshots as self).
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 32 -> 32 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6597664768 at probe
(census log). TMPIMAGE282 probe token 6642286592.
DF_FREE_END 6597435392 at census end (churn during census).
Arithmetic: 7734873-7621831=113042
Arithmetic: 1366881897-1366768855=113042
Arithmetic: 1367204728-1367091686=113042
Arithmetic: 32-27=5
Arithmetic: 8-5=3
Arithmetic: 24-22=2
Arithmetic: 3038+104472+4195=111705
Arithmetic: 8028-6691=1337
Arithmetic: 111705+1337=113042
Arithmetic: 1668659+11997+5816676+117808+8028+104472+4195+3038=7734873
Arithmetic: 929689528+430722241+6232587+117808+8028+104472+4195+3038=1366881897
Arithmetic: 1366881897+322831=1367204728
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+6691=1366768855
Arithmetic: 6597664768-6642286592=-44621824
Arithmetic: 6597435392-6597664768=-229376
Arithmetic: 6597435392-6620573696=-23138304
Arithmetic: 6597664768-6642286592=-44621824
Arithmetic: 8.057-8.016=0.041
Arithmetic: 9.561-9.520=0.041
Arithmetic: 8.061-8.020=0.041
Live free vs TMPIMAGE282 probe by -44621824 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6597664768 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 32
- NONZERO_PHASE_DIRS_LIVE 8
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7734873
- NONZERO_TOTAL_BYTES_DU 1366881897
- ALL_PHASE_DU_TOTAL 1367204728
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6597664768
- DF_FREE_END 6597435392

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-282 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage283` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status205/release245/hangsynth192/health260/assets269/devsess51/push304 + own — tmp/phase-status205 tmp/phase-release245 tmp/phase-hangsynth192 tmp/phase-health260 tmp/phase-assets269 tmp/phase-devsess51 tmp/phase-push304 tmp/phase-tmpimage283 — 4 of 7 briefed present at snapshot scan: status205, release245, hangsynth192, push304);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-assets270).

## Delta vs TMPIMAGE282

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE282:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets270` (3038 nonzero, ACTIVE-UNKNOWN), `phase-hangsynth192` (104472 nonzero, ACTIVE briefed), `phase-photorec49` (0 zero), `phase-push304` (4195 nonzero, ACTIVE briefed), `phase-release245` (0 zero, ACTIVE briefed). Gone vs TMPIMAGE282 census scan: none. Changed: `phase-status205` 6691 -> 8028 (+1337).
Phase dirs excl. own 27 -> 32 (+5; +5 new (assets270, hangsynth192, photorec49, push304, release245) -0 gone = +5; scan snapshot 32, census end 32).
Depth≤2 nonzero total 7621831 -> 7734873 (+113042; status205 6691 -> 8028 +1337 changed, assets270 0 -> 3038 new, hangsynth192 0 -> 104472 new, push304 0 -> 4195 new, photorec49 zero new, release245 zero new, new nonzero +3 dir, gone nonzero -0 dir, net nonzero +3 (5 -> 8), net zero +2 (22 -> 24), guard/ipa/muperfect delta 0, net +113042).
DU nonzero total 1366768855 -> 1366881897 (+113042). All-phase du
total 1367091686 -> 1367204728 (+113042). Zero count 22 -> 24
(depth≤2; new zero photorec49, release245 +2 zero, new nonzero assets270/hangsynth192/push304 no zero effect, gone none no zero effect, net +2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS269 audit PRESENT 25443 at probe (logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE282 audit PRESENT (see prior census). Status205 PRESENT at probe (57889, logs 3, scratch True); release245 PRESENT at probe (30247, logs 1, scratch True); hangsynth192 ABSENT at probe (logs 1, scratch True); health260 PRESENT at probe (17746, logs 19, scratch False); assets269 PRESENT at probe (25443, logs 10, scratch False); devsess51 PRESENT at probe (21298, logs 7, scratch False); push304 ABSENT at probe (logs 0, scratch True). Endprobe churn 0 (32 -> 32).
Briefed-ACTIVE absent dirs at scan: tmp/phase-health260, tmp/phase-assets269, tmp/phase-devsess51 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status205, tmp/phase-release245, tmp/phase-hangsynth192, tmp/phase-push304.
Guard trio fd10/drivers2/pack10 remaining then 8.057/9.561/8.061 at TMPIMAGE282 probe -> now 8.016/9.520/8.020 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:25:39+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.159h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.227h) |
| tmp/phase-assets270 | 3038 | 3038 | 1 | 2026-12-12T12:25:12+02:00 | 2026-12-12T12:25:26+02:00 | ACTIVE-UNKNOWN (<24h, 0.004h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.528h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.776h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.464h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.520h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 8.016h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.434h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.434h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.433h) |
| tmp/phase-hangsynth192 | 104472 | 104472 | 3 | 2026-12-12T12:25:23+02:00 | 2026-12-12T12:25:23+02:00 | ACTIVE briefed (<24h, 0.005h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.433h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 16.715h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.427h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.428h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.427h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 8.020h remaining) |
| tmp/phase-photorec49 | 0 | 0 | 0 | 2026-12-12T12:25:24+02:00 | 2026-12-12T12:25:24+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.004h) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.080h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.978h) |
| tmp/phase-push304 | 4195 | 4195 | 2 | 2026-12-12T12:24:04+02:00 | 2026-12-12T12:25:10+02:00 | ACTIVE briefed (<24h, 0.008h) |
| tmp/phase-release245 | 0 | 0 | 0 | 2026-12-12T12:25:04+02:00 | 2026-12-12T12:25:04+02:00 | ZERO (ACTIVE briefed <24h, 0.010h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.379h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.379h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.378h) |
| tmp/phase-status205 | 8028 | 8028 | 2 | 2026-12-12T12:23:52+02:00 | 2026-12-12T12:23:52+02:00 | ACTIVE briefed (<24h, 0.030h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.378h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.591h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.978h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.078h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.388h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-health260, tmp/phase-assets269, tmp/phase-devsess51 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status205, tmp/phase-release245, tmp/phase-hangsynth192, tmp/phase-push304.
Endprobe churn: scan 32 -> census end 32 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS269 sibling audit PRESENT 25443 at probe (logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 32 (NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
4 of 7 briefed slots excl. own at snapshot scan; census end 32 excl. own).
Nonzero depth≤2 total 7734873 B; nonzero `du -sb` total
1366881897 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367204728 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.337h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (16.715h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.480h old); touch newest 2026-12-11T19:50:13+02:00 (16.591h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:25:39+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE282/TMPIMAGE281/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:25:39+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE282 tokens
(untouched vs TMPIMAGE282); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 8.016 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.520 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 8.020 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:25:39+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 8.016h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 9.520h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 8.020h remaining). Live depth≤2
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
status205/release245/hangsynth192/health260/assets269/devsess51/push304/tmpimage283 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE282 hours 8.057/9.561/8.061 at its probe, TMPIMAGE281 hours 8.088/9.592/8.091 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage283.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 32, NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7734873,
NONZERO_TOTAL_BYTES_DU 1366881897, ALL_PHASE_DU_TOTAL 1367204728,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 8.016/9.520/8.020,
prior 8.057/9.561/8.061,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status205
tmp/phase-release245 tmp/phase-hangsynth192
tmp/phase-health260 tmp/phase-assets269
tmp/phase-devsess51 tmp/phase-push304
tmp/phase-tmpimage283
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets270
tmp/phase-photorec49 tmp/phase-hangsynth192
tmp/stockxbl/xbl.elf,
delta arithmetic 7734873-7621831=113042,
1366881897-1366768855=113042, 1367204728-1367091686=113042,
32-27=5, 8-5=3, 24-22=2,
6597664768, 6642286592,
-44621824, -229376, 6597435392, -23138304, 113042,
3038, 104472, 4195, 8028, 1337, 111705, 25443, 57889, 30247, 17746, 21298, 17.337, 16.715, 16.591, 14.480,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage283-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage283/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage283-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage283-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage283-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage283-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage283.py`,
`logs/phase-tmpimage283-*.log`.
