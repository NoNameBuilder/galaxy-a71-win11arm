# TMPIMAGE294 audit — `tmp/phase-*` census #294 (REPORT ONLY)
Lane TMPIMAGE294. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage294/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage294-*.log`.
Harness: `scripts/test-tmpimage294.py`.
Sources read: `TMPIMAGE293-AUDIT.md` (29 dirs excl. own scan, 6 nonzero
7685514 B depth≤2 / 1366832538 B du at that census — see Tokens;
293 depth≤2 7685514 B / du 1366832538 B, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.699h /
drivers2 9.204h / pack10 7.703h remaining then at
2026-12-12T12:44:39+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6674833408 at TMPIMAGE293),
`ASSETS279-AUDIT.md` sibling snapshot-or-absent: ABSENT at probe below (logs 4, scratch True).
Primary evidence: `logs/phase-tmpimage294-census.log` (probe
2026-12-12T12:46:55+02:00, cutoff 2026-12-11T12:46:55+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status211 audit PRESENT 56172 logs 3 scratch True;
release256 audit PRESENT 30205 logs 0 scratch True;
hangsynth198 audit ABSENT logs 1 scratch True;
shafix101 audit PRESENT 4297 logs 6 scratch False;
assets279 audit ABSENT logs 4 scratch True;
photorec51 audit PRESENT 12901 logs 0 scratch False;
push310 audit ABSENT logs 1 scratch True;
tmpimage294 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-assets279 phase-hangsynth198 phase-push310 phase-release256 phase-shafix101 phase-status211 phase-tmpimage294.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
5 of 7 briefed slots excl. own (phase-status211, phase-release256, phase-hangsynth198, phase-assets279, phase-push310 present; phase-shafix101, phase-photorec51 no dir at snapshot).
Own `phase-tmpimage294` excluded from counts.
Churn TMPIMAGE293 probe (2026-12-12T12:44:39+02:00) -> this probe scan (2026-12-12T12:46:55+02:00):
`phase-devsess53` dir gone vs TMPIMAGE293 census scan;
`phase-hangsynth197` dir gone vs TMPIMAGE293 census scan;
`phase-push309` dir gone vs TMPIMAGE293 census scan;
`phase-assets279`, `phase-hangsynth198`, `phase-push310`, `phase-release256`, `phase-status211`, dirs new at census snapshot scan vs TMPIMAGE293 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS279 audit ABSENT at probe (logs 4, scratch True); sibling snapshot recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 31 -> 31 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6621458432 at probe
 (census log). TMPIMAGE293 probe token 6674833408.
DF_FREE_END 6633951232 at census end (churn during census).
Arithmetic: 7627553-7685514=-57961
Arithmetic: 1366774577-1366832538=-57961
Arithmetic: 1367097408-1367155369=-57961
Arithmetic: 31-29=2
Arithmetic: 7-6=1
Arithmetic: 24-23=1
Arithmetic: 11997+1668659+117808+5816676+2965+1693+7755=7627553
Arithmetic: 430722241+929689528+117808+6232587+2965+1693+7755=1366774577
Arithmetic: 1366774577+322831=1367097408
Arithmetic: 1366644356+117808+2965+1693+7755=1366774577
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6621458432-6674833408=-53374976
Arithmetic: 6633951232-6621458432=12492800
Arithmetic: 6633951232-6674833408=-40882176
Arithmetic: 7.699-7.662=0.037
Arithmetic: 9.204-9.166=0.038
Arithmetic: 7.703-7.665=0.038
Arithmetic: 68379+1995=70374
Arithmetic: 2965+1693+7755=12413
Arithmetic: 12413-70374=-57961
Arithmetic: 1995=1995
Live free vs TMPIMAGE293 probe by -53374976 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6621458432 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7627553
- NONZERO_TOTAL_BYTES_DU 1366774577
- ALL_PHASE_DU_TOTAL 1367097408
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6621458432
- DF_FREE_END 6633951232

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-293 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage294` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status211/release256/hangsynth198/shafix101/assets279/photorec51/push310 + own — tmp/phase-status211 tmp/phase-release256 tmp/phase-hangsynth198 tmp/phase-shafix101 tmp/phase-assets279 tmp/phase-photorec51 tmp/phase-push310 tmp/phase-tmpimage294 — 5 of 7 briefed present at snapshot scan: status211, release256, hangsynth198, assets279, push310);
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

Derived ACTIVE live at probe: status211 audit PRESENT 56172 logs 3 scratch True (dir present scan, 7755 B); release256 audit PRESENT 30205 logs 0 scratch True (dir present scan, ZERO); hangsynth198 audit ABSENT logs 1 scratch True (dir present scan, ZERO); shafix101 audit PRESENT 4297 logs 6 scratch False (no dir at scan); assets279 audit ABSENT logs 4 scratch True (dir present scan, 2965 B); photorec51 audit PRESENT 12901 logs 0 scratch False (no dir at scan); push310 audit ABSENT logs 1 scratch True (dir present scan, 1693 B).

## Delta vs TMPIMAGE293

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE293:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets279` (2965 nonzero), `phase-hangsynth198` (0 zero), `phase-push310` (1693 nonzero), `phase-release256` (0 zero), `phase-status211` (7755 nonzero). Gone vs TMPIMAGE293 census scan: `phase-devsess53` (0 zero), `phase-hangsynth197` (68379 nonzero), `phase-push309` (1995 nonzero). Changed among survivors: none noted (guard/ipa/muperfect exact; other survivors zero unchanged).
Phase dirs excl. own 29 -> 31 (+2; +5 new -3 gone = +2; scan snapshot 31, census end 31).
Depth≤2 nonzero total 7685514 -> 7627553 (-57961; new nonzero 12413, gone nonzero 70374, net nonzero 7 (6 -> 7), net zero 24 (23 -> 24), guard/ipa/muperfect delta 0).
DU nonzero total 1366832538 -> 1366774577 (-57961). All-phase du
total 1367155369 -> 1367097408 (-57961). Zero count 23 -> 24
(depth≤2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS279 audit ABSENT at probe (logs 4, scratch True at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE293 audit PRESENT (see prior census). status211 PRESENT 56172 at probe (logs 3, scratch True). release256 PRESENT 30205 at probe (logs 0, scratch True). hangsynth198 ABSENT at probe (logs 1, scratch True). shafix101 PRESENT 4297 at probe (logs 6, scratch False). assets279 ABSENT at probe (logs 4, scratch True). photorec51 PRESENT 12901 at probe (logs 0, scratch False). push310 ABSENT at probe (logs 1, scratch True).
Endprobe churn +0 (31 -> 31).
Briefed-ACTIVE absent dirs at scan: tmp/phase-shafix101 no dir at snapshot scan, tmp/phase-photorec51 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status211, tmp/phase-release256, tmp/phase-hangsynth198, tmp/phase-assets279, tmp/phase-push310.
Briefed set change vs TMPIMAGE293: status211 replaces status210, release256 replaces release254, hangsynth198 replaces hangsynth197, shafix101/photorec51 replace health268/devsess53, assets279 replaces assets278, push310 replaces push309 (superseded briefed set this lane).
Guard trio fd10/drivers2/pack10 remaining then 7.699/9.204/7.703 at TMPIMAGE293 probe -> now 7.662/9.166/7.665 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:46:55+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.513h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.582h) |
| tmp/phase-assets279 | 2965 | 2965 | 1 | 2026-12-12T12:46:09+02:00 | 2026-12-12T12:46:09+02:00 | ACTIVE briefed nonzero (<24h, 0.013h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.883h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.130h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.819h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.166h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.662h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.789h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.788h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.787h) |
| tmp/phase-hangsynth198 | 0 | 0 | 0 | 2026-12-12T12:46:41+02:00 | 2026-12-12T12:46:41+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.004h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.787h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 17.069h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.782h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.783h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.781h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.665h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.434h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.332h) |
| tmp/phase-push310 | 1693 | 1693 | 1 | 2026-12-12T12:46:15+02:00 | 2026-12-12T12:46:15+02:00 | ACTIVE briefed nonzero (<24h, 0.011h) |
| tmp/phase-release256 | 0 | 0 | 0 | 2026-12-12T12:46:55+02:00 | 2026-12-12T12:46:55+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.000h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.733h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.733h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.733h) |
| tmp/phase-status211 | 7755 | 7755 | 2 | 2026-12-12T12:45:45+02:00 | 2026-12-12T12:45:45+02:00 | ACTIVE briefed nonzero (<24h, 0.020h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.732h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.945h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.332h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.433h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.742h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-shafix101 no dir at snapshot scan, tmp/phase-photorec51 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status211, tmp/phase-release256, tmp/phase-hangsynth198, tmp/phase-assets279, tmp/phase-push310.
Endprobe churn: scan 31 -> census end 31 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS279 sibling audit ABSENT at probe (logs 4, scratch True at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
5 of 7 briefed slots excl. own at snapshot scan; census end 31 excl. own).
Nonzero depth≤2 total 7627553 B; nonzero `du -sb` total
1366774577 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367097408 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.691h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (17.069h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.834h old); touch newest 2026-12-11T19:50:13+02:00 (16.945h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:46:55+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE293/TMPIMAGE292/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:46:55+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE293 tokens
(untouched vs TMPIMAGE293); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.662 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.166 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.665 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:46:55+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.662h remaining), 
2026-12-12T21:56:52+02:00 (drivers2, 9.166h remaining), 
2026-12-12T20:26:51+02:00 (pack10, 7.665h remaining).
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
status211/release256/hangsynth198/shafix101/assets279/photorec51/push310/tmpimage294 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE293 hours 7.699/9.204/7.703 at its probe, TMPIMAGE292 hours 7.734/9.239/7.738 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage294.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7627553,
NONZERO_TOTAL_BYTES_DU 1366774577, ALL_PHASE_DU_TOTAL 1367097408,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.662/9.166/7.665,
prior 7.699/9.204/7.703,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status211
tmp/phase-release256 tmp/phase-hangsynth198
tmp/phase-shafix101 tmp/phase-assets279
tmp/phase-photorec51 tmp/phase-push310
tmp/phase-tmpimage294
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-push310
tmp/phase-assets279 tmp/phase-hangsynth198 tmp/phase-photorec51
tmp/phase-shafix101 tmp/phase-push310 tmp/phase-status211
tmp/stockxbl/xbl.elf,
delta arithmetic 7627553-7685514=-57961,
delta arithmetic 1366774577-1366832538=-57961,
delta arithmetic 1367097408-1367155369=-57961,
delta arithmetic 31-29=2,
delta arithmetic 7-6=1,
delta arithmetic 24-23=1,
delta arithmetic 11997+1668659+117808+5816676+2965+1693+7755=7627553,
delta arithmetic 430722241+929689528+117808+6232587+2965+1693+7755=1366774577,
delta arithmetic 1366774577+322831=1367097408,
delta arithmetic 1366644356+117808+2965+1693+7755=1366774577,
6621458432, 6674833408,
-53374976,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage294-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage294/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage294-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage294-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage294-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage294-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage294.py`,
`logs/phase-tmpimage294-*.log`.
