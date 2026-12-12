# TMPIMAGE284 audit — `tmp/phase-*` census #284 (REPORT ONLY)
Lane TMPIMAGE284. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage284/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage284-*.log`.
Harness: `scripts/test-tmpimage284.py`.
Sources read: `TMPIMAGE283-AUDIT.md` (32 dirs excl. own scan, 8 nonzero
7734873 predecessor token 7734873 B depth≤2 / 1366881897 B du,
24 zero, stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 8.016h /
drivers2 9.520h / pack10 8.020h remaining then at
2026-12-12T12:25:39+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6597664768 at TMPIMAGE283), `ASSETS271-AUDIT.md` sibling
snapshot-or-absent PRESENT 25230 at probe below (logs 4, scratch True).
Primary evidence: `logs/phase-tmpimage284-census.log` (probe
2026-12-12T12:28:45+02:00, cutoff 2026-12-11T12:28:45+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status206 audit PRESENT 55204 logs 6 scratch False;
release246 audit PRESENT 30010 logs 5 scratch False;
hangsynth193 audit ABSENT logs 1 scratch False;
health261 audit PRESENT 17163 logs 19 scratch False;
assets271 audit PRESENT 25230 logs 4 scratch True;
phoneready51 audit PRESENT 11301 logs 7 scratch False;
push304 audit PRESENT 4626 logs 8 scratch False;
tmpimage284 audit ABSENT logs 1 scratch True (own census log at probe).
ACTIVE_NAMES phase-status206 phase-release246 phase-hangsynth193 phase-health261 phase-assets271 phase-phoneready51 phase-push304 phase-tmpimage284.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
1 of 7 briefed slots excl. own (phase-assets271 present; phase-status206, phase-release246, phase-hangsynth193, phase-health261, phase-phoneready51, phase-push304 no dir at snapshot).
Own `phase-tmpimage284` excluded from counts.
Churn TMPIMAGE283 probe (2026-12-12T12:25:39+02:00) -> this probe scan (2026-12-12T12:28:45+02:00):
`phase-assets271`, `phase-push305`, `phase-release247`, `phase-stockready54` dirs new at census snapshot scan vs TMPIMAGE283 census scan;
`phase-assets270`, `phase-hangsynth192`, `phase-photorec49`, `phase-push304`, `phase-release245`, `phase-status205` dirs gone vs TMPIMAGE283 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS271 audit PRESENT 25230 at probe (logs 4, scratch True); sibling snapshot recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 30 -> 30 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6545985536 at probe
(census log). TMPIMAGE283 probe token 6597664768.
DF_FREE_END 6545985536 at census end (churn during census).
Arithmetic: 7618896-7734873=-115977
Arithmetic: 1366765920-1366881897=-115977
Arithmetic: 1367088751-1367204728=-115977
Arithmetic: 30-32=-2
Arithmetic: 5-8=-3
Arithmetic: 25-24=1
Arithmetic: 3756-3038-104472-4195-8028=-115977
Arithmetic: 8028-6691=1337
Arithmetic: 1668659+11997+5816676+117808+3756=7618896
Arithmetic: 929689528+430722241+6232587+117808+3756=1366765920
Arithmetic: 1366765920+322831=1367088751
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+3756=1366765920
Arithmetic: 6545985536-6597664768=-51679232
Arithmetic: 6545985536-6545985536=0
Arithmetic: 6545985536-6597435392=-51449856
Arithmetic: 8.016-7.964=0.052
Arithmetic: 9.520-9.469=0.051
Arithmetic: 8.020-7.968=0.052
Live free vs TMPIMAGE283 probe by -51679232 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6545985536 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7618896
- NONZERO_TOTAL_BYTES_DU 1366765920
- ALL_PHASE_DU_TOTAL 1367088751
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6545985536
- DF_FREE_END 6545985536

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-283 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage284` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status206/release246/hangsynth193/health261/assets271/phoneready51/push304 + own — tmp/phase-status206 tmp/phase-release246 tmp/phase-hangsynth193 tmp/phase-health261 tmp/phase-assets271 tmp/phase-phoneready51 tmp/phase-push304 tmp/phase-tmpimage284 — 1 of 7 briefed present at snapshot scan: assets271);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-push305, phase-release247, phase-stockready54).

## Delta vs TMPIMAGE283

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE283:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets271` (3756 nonzero, ACTIVE briefed), `phase-push305` (0 zero, ACTIVE-UNKNOWN), `phase-release247` (0 zero, ACTIVE-UNKNOWN), `phase-stockready54` (0 zero, ACTIVE-UNKNOWN). Gone vs TMPIMAGE283 census scan: `phase-assets270` (3038), `phase-hangsynth192` (104472), `phase-photorec49` (0), `phase-push304` (4195), `phase-release245` (0), `phase-status205` (8028). Changed among survivors: none noted (guard trio/ipa/muperfect exact; other survivors zero unchanged).
Phase dirs excl. own 32 -> 30 (-2; +4 new (assets271, push305, release247, stockready54) -6 gone (assets270, hangsynth192, photorec49, push304, release245, status205) = -2; scan snapshot 30, census end 30).
Depth≤2 nonzero total 7734873 -> 7618896 (-115977; assets271 0 -> 3756 new, assets270 3038 -> gone, hangsynth192 104472 -> gone, push304 4195 -> gone, status205 8028 -> gone, new nonzero +1 dir, gone nonzero -4 dir, net nonzero -3 (8 -> 5), net zero +1 (24 -> 25), guard/ipa/muperfect delta 0, net -115977).
DU nonzero total 1366881897 -> 1366765920 (-115977). All-phase du
total 1367204728 -> 1367088751 (-115977). Zero count 24 -> 25
(depth≤2; gone zero photorec49, release245 -2 zero, new zero push305/release247/stockready54 +3 zero, new nonzero assets271 no zero effect, gone nonzero assets270/hangsynth192/push304/status205 -4 nonzero no zero effect, net +1; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS271 audit PRESENT 25230 at probe (logs 4, scratch True at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE283 audit PRESENT (see prior census). Status206 PRESENT at probe (55204, logs 6, scratch False); release246 PRESENT at probe (30010, logs 5, scratch False); hangsynth193 ABSENT at probe (logs 1, scratch False); health261 PRESENT at probe (17163, logs 19, scratch False); assets271 PRESENT at probe (25230, logs 4, scratch True); phoneready51 PRESENT at probe (11301, logs 7, scratch False); push304 PRESENT at probe (4626, logs 8, scratch False). Endprobe churn 0 (30 -> 30).
Briefed-ACTIVE absent dirs at scan: tmp/phase-status206, tmp/phase-release246, tmp/phase-hangsynth193, tmp/phase-health261, tmp/phase-phoneready51, tmp/phase-push304 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets271.
Guard trio fd10/drivers2/pack10 remaining then 8.016/9.520/8.020 at TMPIMAGE283 probe -> now 7.964/9.469/7.968 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:28:45+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.211h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.279h) |
| tmp/phase-assets271 | 3756 | 3756 | 1 | 2026-12-12T12:27:03+02:00 | 2026-12-12T12:27:03+02:00 | ACTIVE briefed (<24h, 0.028h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.580h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.827h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.516h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.469h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.964h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.486h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.485h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.485h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.484h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 16.766h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.479h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.480h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.478h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.968h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.132h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.030h) |
| tmp/phase-push305 | 0 | 0 | 0 | 2026-12-12T12:28:04+02:00 | 2026-12-12T12:28:04+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.011h) |
| tmp/phase-release247 | 0 | 0 | 0 | 2026-12-12T12:28:16+02:00 | 2026-12-12T12:28:16+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.008h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.430h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.430h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.430h) |
| tmp/phase-stockready54 | 0 | 0 | 0 | 2026-12-12T12:28:24+02:00 | 2026-12-12T12:28:24+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.006h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.429h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.642h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.030h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.130h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.440h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status206, tmp/phase-release246, tmp/phase-hangsynth193, tmp/phase-health261, tmp/phase-phoneready51, tmp/phase-push304 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets271.
Endprobe churn: scan 30 -> census end 30 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS271 sibling audit PRESENT 25230 at probe (logs 4, scratch True at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
1 of 7 briefed slots excl. own at snapshot scan; census end 30 excl. own).
Nonzero depth≤2 total 7618896 B; nonzero `du -sb` total
1366765920 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367088751 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.388h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (16.766h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.531h old); touch newest 2026-12-11T19:50:13+02:00 (16.642h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:28:45+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE283/TMPIMAGE282/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:28:45+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE283 tokens
(untouched vs TMPIMAGE283); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.964 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.469 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.968 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:28:45+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.964h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 9.469h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 7.968h remaining). Live depth≤2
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
status206/release246/hangsynth193/health261/assets271/phoneready51/push304/tmpimage284 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE283 hours 8.016/9.520/8.020 at its probe, TMPIMAGE282 hours 8.057/9.561/8.061 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage284.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7618896,
NONZERO_TOTAL_BYTES_DU 1366765920, ALL_PHASE_DU_TOTAL 1367088751,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.964/9.469/7.968,
prior 8.016/9.520/8.020,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status206
tmp/phase-release246 tmp/phase-hangsynth193
tmp/phase-health261 tmp/phase-assets271
tmp/phase-phoneready51 tmp/phase-push304
tmp/phase-tmpimage284
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets271
tmp/phase-push305 tmp/phase-release247 tmp/phase-stockready54
tmp/stockxbl/xbl.elf,
delta arithmetic 7618896-7734873=-115977,
1366765920-1366881897=-115977, 1367088751-1367204728=-115977,
30-32=-2, 5-8=-3, 25-24=1,
6545985536, 6597664768,
-51679232, 0, 6597435392, -51449856, -115977,
3756, 104472, 4195, 8028, 3038, 55204, 30010, 17163, 25230, 11301, 4626, 17.388, 16.766, 16.642, 14.531,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage284-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage284/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage284-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage284-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage284-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage284-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage284.py`,
`logs/phase-tmpimage284-*.log`.
