# TMPIMAGE305 audit — `tmp/phase-*` census #305 (REPORT ONLY)
Lane TMPIMAGE305. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage305/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage305-*.log`.
Harness: `scripts/test-tmpimage305.py`.
Sources read: `TMPIMAGE304-AUDIT.md` (30 dirs excl. own scan, 5 nonzero
7640483 B depth≤2 / 1366787507 B du at that census; 25 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.347h /
drivers2 8.851h / pack10 7.351h remaining then at
2026-12-12T13:05:48+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6341652480,
DF_FREE_END 6366597120 at TMPIMAGE304),
`ASSETS289-AUDIT.md` sibling snapshot-or-absent: ABSENT at probe below (logs 4, scratch True).
Primary evidence: `logs/phase-tmpimage305-census.log` (probe
  2026-12-12T13:07:15+02:00, cutoff 2026-12-11T13:07:15+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status217 audit PRESENT 54947 logs 4 scratch False;
release266 audit PRESENT 30519 logs 5 scratch False;
hangsynth204 audit ABSENT logs 2 scratch False;
shafix103 audit ABSENT logs 3 scratch True;
assets289 audit ABSENT logs 4 scratch True;
phoneready55 audit PRESENT 11188 logs 6 scratch False;
push316 audit ABSENT logs 1 scratch True;
tmpimage305 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status217 phase-release266 phase-hangsynth204 phase-shafix103 phase-assets289 phase-phoneready55 phase-push316 phase-tmpimage305.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-assets289, phase-push316, phase-shafix103 present; phase-status217, phase-release266, phase-hangsynth204, phase-phoneready55 no dir at snapshot).
Own `phase-tmpimage305` excluded from counts.
Churn TMPIMAGE304 probe (2026-12-12T13:05:48+02:00) -> this probe scan (2026-12-12T13:07:15+02:00):
`phase-assets288`, `phase-health277`, `phase-push315`, `phase-status217` dirs gone vs TMPIMAGE304 census scan;
`phase-assets289`, `phase-push316`, `phase-shafix103` dirs new at census snapshot scan vs TMPIMAGE304 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS289 audit ABSENT at probe (logs 4, scratch True); sibling snapshot recorded.
End churn in census log: none (29 -> 29 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 29 -> 29 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6415126528 at probe
 (census log). TMPIMAGE304 probe token 6341652480.
DF_FREE_END 6414774272 at census end.
Arithmetic: 7621691-7640483=-18792
Arithmetic: 1366768715-1366787507=-18792
Arithmetic: 1367091546-1367110338=-18792
Arithmetic: 29-30=-1
Arithmetic: 7-5=2
Arithmetic: 22-25=-3
Arithmetic: 2914+3301+336=6551
Arithmetic: 6551-25343=-18792
Arithmetic: 2914+11997+1668659+117808+5816676+3301+336=7621691
Arithmetic: 2914+430722241+929689528+117808+6232587+3301+336=1366768715
Arithmetic: 1366768715+322831=1367091546
Arithmetic: 7640483-18792=7621691
Arithmetic: 1366787507-18792=1366768715
Arithmetic: 1367110338-18792=1367091546
Arithmetic: 7621691+18792=7640483
Arithmetic: 22+7=29
Arithmetic: 6551+117808=124359
Arithmetic: 7621691-7497332=124359
Arithmetic: 1366768715-1366644356=124359
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6415126528-6341652480=73474048
Arithmetic: 6414774272-6415126528=-352256
Arithmetic: 6414774272-6366597120=48177152
Arithmetic: 6415126528-6366597120=48529408
Arithmetic: 6415126528-6404911104=10215424
Arithmetic: 7.347-7.323=0.024
Arithmetic: 8.851-8.827=0.024
Arithmetic: 7.351-7.327=0.024
Live free vs TMPIMAGE304 probe by 73474048 B; DF volatile (-352256 B live->end in census seconds, sibling activity, no
per-lane attribution), re-measure live before any build. Notable:
6415126528 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7621691
- NONZERO_TOTAL_BYTES_DU 1366768715
- ALL_PHASE_DU_TOTAL 1367091546
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6415126528
- DF_FREE_END 6414774272

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-304 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage305` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status217/release266/hangsynth204/shafix103/assets289/phoneready55/push316 + own — tmp/phase-status217 tmp/phase-release266 tmp/phase-hangsynth204 tmp/phase-shafix103 tmp/phase-assets289 tmp/phase-phoneready55 tmp/phase-push316 tmp/phase-tmpimage305 — 3 of 7 briefed present at snapshot scan: assets289, push316, shafix103);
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

Derived ACTIVE live at probe: status217 audit PRESENT 54947 logs 4 scratch False; release266 audit PRESENT 30519 logs 5 scratch False; hangsynth204 audit ABSENT logs 2 scratch False; shafix103 audit ABSENT logs 3 scratch True; assets289 audit ABSENT logs 4 scratch True; phoneready55 audit PRESENT 11188 logs 6 scratch False; push316 audit ABSENT logs 1 scratch True; tmpimage305 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE304

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE304:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 2026-12-11T23:00:03+02:00. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets289` (2914 nonzero), `phase-push316` (3301 nonzero), `phase-shafix103` (336 nonzero). Gone vs TMPIMAGE304 census scan: `phase-assets288` (25343 nonzero), `phase-health277` (0 zero), `phase-push315` (0 zero), `phase-status217` (0 zero). Changed among survivors: none nonzero (guard/ipa/muperfect exact, other survivors zero unchanged).
Phase dirs excl. own 30 -> 29 (-1; +3 new -4 gone = -1; scan snapshot 29, census end 29).
Depth≤2 nonzero total 7640483 -> 7621691 (-18792; new nonzero dirs 6551, gone nonzero 25343, survivor gain 0, net nonzero 7 (5 -> 7), net zero 22 (25 -> 22), guard/ipa/muperfect delta 0).
DU nonzero total 1366787507 -> 1366768715 (-18792). All-phase du
total 1367110338 -> 1367091546 (-18792). Zero count 25 -> 22
(depth≤2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS289 audit ABSENT at probe (logs 4, scratch True at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE304 audit PRESENT (see prior census). status217 audit PRESENT 54947 logs 4 scratch False; release266 audit PRESENT 30519 logs 5 scratch False; hangsynth204 audit ABSENT logs 2 scratch False; shafix103 audit ABSENT logs 3 scratch True; assets289 audit ABSENT logs 4 scratch True; phoneready55 audit PRESENT 11188 logs 6 scratch False; push316 audit ABSENT logs 1 scratch True; tmpimage305 audit ABSENT logs 1 scratch True.
Endprobe churn -1 (30 -> 29).
Briefed-ACTIVE absent dirs at scan: tmp/phase-status217, tmp/phase-release266, tmp/phase-hangsynth204, tmp/phase-phoneready55 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets289, tmp/phase-push316, tmp/phase-shafix103.
Briefed set change vs TMPIMAGE304: status217 retained, release266 replaces release265, hangsynth204 replaces hangsynth203, shafix103 new slot replacing health276 (health277 was present at TMPIMAGE304, not briefed then, gone now), assets289 replaces assets288, phoneready55 new slot replacing photorec53, push316 replaces push315, tmpimage305 replaces tmpimage304.
Guard trio fd10/drivers2/pack10 remaining then 7.347/8.851/7.351 at TMPIMAGE304 probe -> now 7.323/8.827/7.327 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T13:07:15+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.852h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.920h) |
| tmp/phase-assets289 | 2914 | 2914 | 1 | 2026-12-12T13:06:13+02:00 | 2026-12-12T13:06:13+02:00 | ACTIVE briefed nonzero (<24h, 0.017h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.222h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.469h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.158h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 8.827h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.323h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.127h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.127h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.126h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.126h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 17.408h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.120h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.121h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 14.120h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.327h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.773h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.671h) |
| tmp/phase-push316 | 3301 | 3301 | 2 | 2026-12-12T13:07:07+02:00 | 2026-12-12T13:07:07+02:00 | ACTIVE briefed nonzero (<24h, 0.002h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.072h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.072h) |
| tmp/phase-shafix103 | 336 | 336 | 2 | 2026-12-12T13:06:49+02:00 | 2026-12-12T13:06:49+02:00 | ACTIVE briefed nonzero (<24h, 0.007h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.071h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.071h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 17.284h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.671h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.771h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.081h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status217, tmp/phase-release266, tmp/phase-hangsynth204, tmp/phase-phoneready55 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets289, tmp/phase-push316, tmp/phase-shafix103.
Endprobe churn: scan 29 -> census end 29 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS289 sibling audit ABSENT at probe (logs 4, scratch True at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 29 excl. own).
Nonzero depth≤2 total 7621691 B; nonzero `du -sb` total
1366768715 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367091546 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (18.030h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (17.408h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(15.173h old); touch newest 2026-12-11T19:50:13+02:00 (17.284h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T13:07:15+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE304/TMPIMAGE303/TMPRECLAIM1, re-timed live
at probe 2026-12-12T13:07:15+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE304 tokens
(untouched vs TMPIMAGE304); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.323 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 8.827 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.327 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T13:07:15+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.323h remaining),
2026-12-12T21:56:52+02:00 (drivers2, 8.827h remaining),
2026-12-12T20:26:51+02:00 (pack10, 7.327h remaining).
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
status217/release266/hangsynth204/shafix103/assets289/phoneready55/push316/tmpimage305 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE304 hours 7.347/8.851/7.351 at its probe, TMPIMAGE303 hours 7.381/8.885/7.385 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage305.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7621691,
NONZERO_TOTAL_BYTES_DU 1366768715, ALL_PHASE_DU_TOTAL 1367091546,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.323/8.827/7.327,
prior 7.347/8.851/7.351,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status217
tmp/phase-release266 tmp/phase-hangsynth204
tmp/phase-shafix103 tmp/phase-assets289
tmp/phase-phoneready55 tmp/phase-push316
tmp/phase-tmpimage305
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7621691-7640483=-18792,
delta arithmetic 1366768715-1366787507=-18792,
delta arithmetic 1367091546-1367110338=-18792,
delta arithmetic 29-30=-1,
delta arithmetic 22+7=29,
6415126528, 6341652480,
73474048,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage305-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage305/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage305-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage305-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage305-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage305-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage305.py`,
`logs/phase-tmpimage305-*.log`.
