# TMPIMAGE308 audit — `tmp/phase-*` census #308 (REPORT ONLY)
Lane TMPIMAGE308. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage308/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage308-*.log`.
Harness: `scripts/test-tmpimage308.py`.
Sources read: `TMPIMAGE307-AUDIT.md` (27 dirs excl. own scan, 5 nonzero
7617113 B depth≤2 / 1366764137 B du, 22 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.277h /
drivers2 8.781h / pack10 7.281h remaining then at
2026-12-12T13:10:01+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B),
`ASSETS291-AUDIT.md` sibling snapshot-or-absent: PRESENT 27730 B at probe below (logs 10, scratch False).
Primary evidence: `logs/phase-tmpimage308-census.log` (probe
  2026-12-12T13:12:48+02:00, cutoff 2026-12-11T13:12:48+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status219 audit PRESENT 59861 logs 2 scratch True;
release269 audit PRESENT 30070 logs 6 scratch False;
hangsynth205 audit ABSENT logs 6 scratch False;
health280 audit PRESENT 22346 logs 16 scratch True;
assets291 audit PRESENT 27730 logs 10 scratch False;
devsess56 audit ABSENT logs 0 scratch False;
push317 audit ABSENT logs 6 scratch True;
tmpimage308 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status219 phase-release269 phase-hangsynth205 phase-health280 phase-assets291 phase-devsess56 phase-push317 phase-tmpimage308.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-status219, phase-health280, phase-push317 present; phase-release269, phase-hangsynth205, phase-assets291, phase-devsess56 no dir at snapshot).
Own `phase-tmpimage308` excluded from counts.
Churn TMPIMAGE307 probe (2026-12-12T13:10:01+02:00) -> this probe scan (2026-12-12T13:12:48+02:00):
`phase-hangsynth205` 1973 dirs gone vs TMPIMAGE307 census scan;
`phase-health280` 41, `phase-push317` 0, `phase-status219` 6274 new at census snapshot scan vs TMPIMAGE307 census scan;
no survivor size changes (guard trio + ipa + muperfect unchanged);
ASSETS291 audit PRESENT 27730 at probe (logs 10, scratch False); sibling snapshot recorded.
End churn in census log: none (29 -> 29 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 29 -> 29 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6312239104 at probe
 (census log). TMPIMAGE307 probe token 6367358976.
DF_FREE_END 6311362560 at census end.
Arithmetic: 7621455-7617113=4342
Arithmetic: 1366768479-1366764137=4342
Arithmetic: 1367091310-1367086968=4342
Arithmetic: 29-27=2
Arithmetic: 6-5=1
Arithmetic: 23-22=1
Arithmetic: 41+6274=6315
Arithmetic: 6315-1973=4342
Arithmetic: 11997+1668659+41+117808+5816676+6274=7621455
Arithmetic: 430722241+929689528+41+117808+6232587+6274=1366768479
Arithmetic: 1366768479+322831=1367091310
Arithmetic: 7617113+4342=7621455
Arithmetic: 1366764137+4342=1366768479
Arithmetic: 1367086968+4342=1367091310
Arithmetic: 23+6=29
Arithmetic: 117808+41+6274=124123
Arithmetic: 7621455-7497332=124123
Arithmetic: 1366768479-1366644356=124123
Arithmetic: 1366644356+124123=1366768479
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6312239104-6367358976=-55119872
Arithmetic: 6311362560-6312239104=-876544
Arithmetic: 6311362560-6367010816=-55648256
Arithmetic: 6312239104-6367010816=-54771712
Arithmetic: 7.277-7.230=0.047
Arithmetic: 8.781-8.734=0.047
Arithmetic: 7.281-7.234=0.047
Live free vs TMPIMAGE307 probe by -55119872 B; DF volatile (-876544 B live->end in census seconds, sibling activity, no
per-lane attribution), re-measure live before any build. Notable:
6312239104 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7621455
- NONZERO_TOTAL_BYTES_DU 1366768479
- ALL_PHASE_DU_TOTAL 1367091310
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6312239104
- DF_FREE_END 6311362560

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-307 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2, `phase-push317` briefed-active zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage308` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status219/release269/hangsynth205/health280/assets291/devsess56/push317 + own — tmp/phase-status219 tmp/phase-release269 tmp/phase-hangsynth205 tmp/phase-health280 tmp/phase-assets291 tmp/phase-devsess56 tmp/phase-push317 tmp/phase-tmpimage308 — 3 of 7 briefed present at snapshot scan: phase-status219, phase-health280, phase-push317);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, present live but not in briefed set).

Derived ACTIVE live at probe: status219 audit PRESENT 59861 logs 2 scratch True; release269 audit PRESENT 30070 logs 6 scratch False; hangsynth205 audit ABSENT logs 6 scratch False; health280 audit PRESENT 22346 logs 16 scratch True; assets291 audit PRESENT 27730 logs 10 scratch False; devsess56 audit ABSENT logs 0 scratch False; push317 audit ABSENT logs 6 scratch True; tmpimage308 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE307

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE307:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 2026-12-11T23:00:03+02:00. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-health280` (41 nonzero), `phase-push317` (0 zero), `phase-status219` (6274 nonzero). Gone vs TMPIMAGE307 census scan: `phase-hangsynth205` (1973 nonzero). No survivor changes.
Phase dirs excl. own 27 -> 29 (+2; +3 new -1 gone = +2; scan snapshot 29, census end 29).
Depth≤2 nonzero total 7617113 -> 7621455 (+4342; new nonzero dirs 6315, survivor gain 0, gone nonzero 1973, net nonzero 6 (5 -> 6), net zero 23 (22 -> 23), guard/ipa/muperfect delta 0).
DU nonzero total 1366764137 -> 1366768479 (+4342). All-phase du
total 1367086968 -> 1367091310 (+4342). Zero count 22 -> 23
(depth≤2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS291 audit PRESENT 27730 at probe (logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE307 audit PRESENT (see prior census). status219 audit PRESENT 59861 logs 2 scratch True; release269 audit PRESENT 30070 logs 6 scratch False; hangsynth205 audit ABSENT logs 6 scratch False; health280 audit PRESENT 22346 logs 16 scratch True; assets291 audit PRESENT 27730 logs 10 scratch False; devsess56 audit ABSENT logs 0 scratch False; push317 audit ABSENT logs 6 scratch True; tmpimage308 audit ABSENT logs 1 scratch True.
Endprobe churn +2 (27 -> 29).
Briefed-ACTIVE absent dirs at scan: tmp/phase-release269, tmp/phase-hangsynth205, tmp/phase-assets291, tmp/phase-devsess56 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status219, tmp/phase-health280, tmp/phase-push317.
Briefed set change vs TMPIMAGE307: status219 replaces status218, release269 retained, hangsynth205 replaces hangsynth204, health280 replaces shafix104, assets291 replaces assets290, devsess56 replaces stocksess57, push317 replaces push316, tmpimage308 replaces tmpimage307.
Guard trio fd10/drivers2/pack10 remaining then 7.277/8.781/7.281 at TMPIMAGE307 probe -> now 7.230/8.734/7.234 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T13:12:48+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.945h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.013h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.314h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.562h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.250h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 8.734h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.230h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.220h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.220h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.219h) |
| tmp/phase-health280 | 41 | 41 | 1 | 2026-12-12T13:12:08+02:00 | 2026-12-12T13:12:08+02:00 | ACTIVE (briefed nonzero <24h, 0.011h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.219h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 17.500h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.213h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.214h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 14.212h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.234h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.866h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.764h) |
| tmp/phase-push317 | 0 | 0 | 0 | 2026-12-12T13:10:11+02:00 | 2026-12-12T13:10:11+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.044h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.165h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.164h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.164h) |
| tmp/phase-status219 | 6274 | 6274 | 1 | 2026-12-12T13:11:02+02:00 | 2026-12-12T13:11:02+02:00 | ACTIVE (briefed nonzero <24h, 0.029h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.164h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 17.376h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.764h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.864h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.174h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release269, tmp/phase-hangsynth205, tmp/phase-assets291, tmp/phase-devsess56 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status219, tmp/phase-health280, tmp/phase-push317.
Endprobe churn: scan 29 -> census end 29 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS291 sibling audit PRESENT 27730 at probe (logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 29 excl. own).
Nonzero depth≤2 total 7621455 B; nonzero `du -sb` total
1366768479 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367091310 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (18.123h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (17.500h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(15.266h old); touch newest 2026-12-11T19:50:13+02:00 (17.376h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T13:12:48+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE307/TMPIMAGE306/TMPRECLAIM1, re-timed live
at probe 2026-12-12T13:12:48+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE307 tokens
(untouched vs TMPIMAGE307); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.230 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 8.734 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.234 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T13:12:48+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.230h remaining),
2026-12-12T21:56:52+02:00 (drivers2, 8.734h remaining),
2026-12-12T20:26:51+02:00 (pack10, 7.234h remaining).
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
status219/release269/hangsynth205/health280/assets291/devsess56/push317/tmpimage308 unless superseded explicitly); G4 path ≠ tmp/stockxbl
and tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.
Token: reclaim-after-crossings+G1..G6

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(ipa 2026-12-12T19:42:46+02:00, touch 2026-12-12T19:50:13+02:00, then fd10 guard 2026-12-12T20:26:37+02:00,
pack10 guard 2026-12-12T20:26:51+02:00, checkfix 2026-12-12T20:39:06+02:00, winhostspec 2026-12-12T21:20:57+02:00, drivers2 guard 2026-12-12T21:56:52+02:00) —
re-census then. Prior TMPIMAGE307 hours 7.277/8.781/7.281 at its probe, TMPIMAGE306 hours 7.299/8.803/7.303 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage308.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7621455,
NONZERO_TOTAL_BYTES_DU 1366768479, ALL_PHASE_DU_TOTAL 1367091310,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.230/8.734/7.234,
prior 7.277/8.781/7.281,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status219
tmp/phase-release269 tmp/phase-hangsynth205
tmp/phase-health280 tmp/phase-assets291
tmp/phase-devsess56 tmp/phase-push317
tmp/phase-tmpimage308
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7621455-7617113=4342,
delta arithmetic 1366768479-1366764137=4342,
delta arithmetic 1367091310-1367086968=4342,
delta arithmetic 29-27=2,
delta arithmetic 23+6=29,
6312239104, 6367358976,
-55119872,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage308-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage308/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage308-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage308-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage308-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage308-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage308.py`,
`logs/phase-tmpimage308-*.log`.
