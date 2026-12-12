# TMPIMAGE218 audit — `tmp/phase-*` census #218 (REPORT ONLY)
Lane TMPIMAGE218. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage218/` (census script, removed
at end, verified absent).
Logs: `logs/phase-tmpimage218-*.log`.
Harness: `scripts/test-tmpimage218.py`.
Sources read: `TMPIMAGE217-AUDIT.md` (30 dirs excl. own, 7 nonzero
 7671829 B depth≤2 / 1366818853 B du, 23 zero, stale 0,
 stockxbl keeper 4194304 B; HOLD trio fd10 11.607h /
 drivers2 13.112h / pack10 11.611h remaining then at
 2026-12-12T08:50:10+02:00 probe, crossings TODAY
 2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
 drivers2 / 2026-12-12T20:26:51+02:00 pack10,
 conditional 1366644356 B), `ASSETS209-AUDIT.md` sibling
 snapshot-or-absent (PRESENT 33145 at probe below, logs 3, scratch PRESENT).
Primary evidence: `logs/phase-tmpimage218-census.log` (probe
 2026-12-12T08:52:50+02:00, cutoff 2026-12-11T08:52:50+02:00;
 end listdir re-check in same log 2026-12-12T08:52:51+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status168 audit ABSENT logs 1 scratch PRESENT;
release186 audit ABSENT logs 1 scratch PRESENT;
hangsynth152 audit ABSENT logs 1 scratch PRESENT;
health201 audit PRESENT 22095 logs 17 scratch PRESENT;
assets209 audit PRESENT 33145 logs 3 scratch PRESENT;
stockready40 audit ABSENT logs 0 scratch ABSENT;
push260 audit PRESENT 4200 logs 6 scratch ABSENT;
tmpimage218 audit ABSENT logs 1 scratch PRESENT;
tmpimage217 audit PRESENT 21244 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status168 phase-release186 phase-hangsynth152 phase-health201 phase-assets209 phase-stockready40 phase-push260 phase-tmpimage218.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 5 of 7 briefed slots excl. own (phase-assets209, phase-hangsynth152, phase-health201, phase-release186, phase-status168 present; phase-stockready40, phase-push260 no dir at snapshot).
Own `phase-tmpimage218` excluded from counts.
Churn TMPIMAGE217 probe (2026-12-12T08:50:10+02:00) -> this probe scan (2026-12-12T08:52:50+02:00):
`phase-assets208`, `phase-hangsynth151`, `phase-health200`, `phase-status167` dirs gone vs TMPIMAGE217 census;
`phase-assets209`, `phase-hangsynth152`, `phase-health201`, `phase-release186`, `phase-status168` dirs new at census snapshot vs TMPIMAGE217 census (next-generation lanes);
guard trio + ipa + muperfect unchanged;
ASSETS209 audit PRESENT 33145 at probe (logs 3, scratch PRESENT); snapshot-or-absent, may churn after probe — snapshot only.
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T08:52:50+02:00 -> 2026-12-12T08:52:51+02:00: dir list 31 -> 31 excl. own (+0, listdir only, no sizes);
sibling snapshots probe vs endprobe identical.
Endprobe siblings: status168 audit ABSENT logs 1 scratch PRESENT; release186 audit ABSENT logs 1 scratch PRESENT; hangsynth152 audit ABSENT logs 1 scratch PRESENT; health201 audit PRESENT 22095 logs 17 scratch PRESENT; assets209 audit PRESENT 33145 logs 3 scratch PRESENT; stockready40 audit ABSENT logs 0 scratch ABSENT; push260 audit PRESENT 4200 logs 6 scratch ABSENT; tmpimage218 audit ABSENT logs 1 scratch PRESENT; tmpimage217 audit PRESENT 21244 logs 6 scratch ABSENT.
Disk watch: census-live DF_FREE_LIVE 7522009088 at probe
(census log). TMPIMAGE217 probe token 7529111552.
Arithmetic: 7522009088-7529111552=-7102464
Arithmetic: 7668347-7671829=-3482
Arithmetic: 1366815371-1366818853=-3482
Arithmetic: 1367138202-1367141684=-3482
Arithmetic: 31-30=1
Arithmetic: 7-7=0
Arithmetic: 24-23=1
Arithmetic: 7671829-3220-49647-3822+16138+32259+4810=7668347
Arithmetic: -3220-49647-3822+16138+32259+4810=-3482
Arithmetic: 3220+49647+3822=56689
Arithmetic: 16138+32259+4810=53207
Arithmetic: 53207-56689=-3482
Arithmetic: 11997+16138+32259+1668659+117808+5816676+4810=7668347
Arithmetic: 430722241+16138+32259+929689528+117808+6232587+4810=1366815371
Arithmetic: 1366815371+322831=1367138202
Live free vs TMPIMAGE217 probe by -7102464 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7522009088 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7668347
- NONZERO_TOTAL_BYTES_DU 1366815371
- ALL_PHASE_DU_TOTAL 1367138202
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7522009088

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-217 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage218` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status168/release186/hangsynth152/health201/assets209/stockready40/push260 + own — tmp/phase-status168 tmp/phase-release186 tmp/phase-hangsynth152 tmp/phase-health201 tmp/phase-assets209 tmp/phase-stockready40 tmp/phase-push260 tmp/phase-tmpimage218 — 5 of 7 briefed present at snapshot scan: assets209, hangsynth152, health201, release186, status168);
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

## Delta vs TMPIMAGE217

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE217:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE217 census scan: `phase-assets208`, `phase-hangsynth151`, `phase-health200`, `phase-status167`.
New at census snapshot scan: `phase-assets209`, `phase-hangsynth152`, `phase-health201`, `phase-release186`, `phase-status168`.
Phase dirs excl. own 30 -> 31 (+1; +5 new (assets209, hangsynth152, health201, release186, status168) -4 gone (assets208, hangsynth151, health200, status167) = +1; scan snapshot 31, endprobe 31).
Depth≤2 nonzero total 7671829 -> 7668347 (-3482; gone nonzero -56689 (assets208 3220, hangsynth151 49647, status167 3822),
new nonzero +53207 (assets209 16138, health201 32259, status168 4810),
gone zero -1 dir (health200),
new zero +2 dirs (hangsynth152, release186),
guard/ipa/muperfect delta 0,
net -3482).
Arithmetic: 7668347-7671829=-3482
Arithmetic: 1366815371-1366818853=-3482
Arithmetic: 1367138202-1367141684=-3482
Arithmetic: 31-30=1
Arithmetic: 7-7=0
Arithmetic: 24-23=1
Arithmetic: 7671829-3220-49647-3822+16138+32259+4810=7668347
DU nonzero total 1366818853 -> 1366815371 (-3482). All-phase du
total 1367141684 -> 1367138202 (-3482). Zero count 23 -> 24
(depth≤2; gone zero health200, gone nonzero assets208/hangsynth151/status167, new zero hangsynth152/release186, new nonzero assets209/health201/status168).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS209 audit PRESENT 33145 at probe, scratch PRESENT at both census snapshots; snapshot-or-absent recorded, sibling may churn after. TMPIMAGE217 audit PRESENT at probe (21244 B, logs 6, scratch ABSENT). Status168 audit ABSENT, release186 ABSENT, hangsynth152 ABSENT, health201 PRESENT 22095, stockready40 ABSENT, push260 PRESENT 4200 at probe.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T08:52:50+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.612h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.680h) |
| tmp/phase-assets209 | 16138 | 16138 | 2 | 2026-12-12T08:52:44+02:00 | 2026-12-12T08:52:44+02:00 | ACTIVE briefed (<24h, 0.002h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.981h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.229h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.917h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.067h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 11.563h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.887h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.887h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.886h) |
| tmp/phase-hangsynth152 | 0 | 0 | 0 | 2026-12-12T08:51:46+02:00 | 2026-12-12T08:51:46+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.018h) |
| tmp/phase-health201 | 32259 | 32259 | 5 | 2026-12-12T08:52:49+02:00 | 2026-12-12T08:52:49+02:00 | ACTIVE briefed (<24h, 0.000h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.886h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 13.168h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.880h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.881h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.880h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 11.567h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.533h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.431h) |
| tmp/phase-release186 | 0 | 0 | 0 | 2026-12-12T08:52:45+02:00 | 2026-12-12T08:52:45+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.001h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.832h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.832h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.831h) |
| tmp/phase-status168 | 4810 | 4810 | 1 | 2026-12-12T08:52:06+02:00 | 2026-12-12T08:52:06+02:00 | ACTIVE briefed (<24h, 0.012h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.831h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.044h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.431h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.531h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.841h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-stockready40, tmp/phase-push260 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets209, tmp/phase-hangsynth152, tmp/phase-health201, tmp/phase-release186, tmp/phase-status168.
Endprobe churn: +0 31 -> 31 excl. own (listdir only); sibling snapshots probe vs endprobe identical.
ASSETS209 sibling audit PRESENT 33145 at probe (logs 3, scratch PRESENT at both census snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 5 of 7 briefed slots excl. own at snapshot scan; endprobe 31 excl. own).
Nonzero depth≤2 total 7668347 B; nonzero `du -sb` total
1366815371 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367138202 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (13.790h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (13.168h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(10.933h old); touch newest 2026-12-11T19:50:13+02:00 (13.044h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:52:50+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE217/TMPIMAGE216/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:52:50+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE217 tokens
(untouched vs TMPIMAGE217); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 11.563 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.067 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 11.567 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:52:50+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 11.563h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.067h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 11.567h remaining). Live depth≤2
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
status168/release186/hangsynth152/health201/assets209/stockready40/push260/tmpimage218 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE217 hours 11.607/13.112/11.611 at its probe, TMPIMAGE216 hours 11.631/13.135/11.635 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage218.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7668347,
NONZERO_TOTAL_BYTES_DU 1366815371, ALL_PHASE_DU_TOTAL 1367138202,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 11.563/13.067/11.567,
prior 11.607/13.112/11.611,
prior2 11.631/13.135/11.635,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status168
tmp/phase-release186 tmp/phase-hangsynth152
tmp/phase-health201 tmp/phase-assets209
tmp/phase-stockready40 tmp/phase-push260
tmp/phase-tmpimage218
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/phase-assets208 tmp/phase-hangsynth151
tmp/phase-health200 tmp/phase-status167
tmp/stockxbl/xbl.elf,
delta arithmetic 7668347-7671829=-3482,
1366815371-1366818853=-3482, 1367138202-1367141684=-3482,
31-30=1, 7-7=0, 24-23=1,
7522009088, 7529111552,
-7102464, -3482, 13.790, 13.168, 13.044, 10.933,
22095, 4200, 33145, 21244, 16138, 32259, 4810, 3220, 3822, 49647,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage218-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage218/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage218-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage218-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage218-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage218-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage218.py`,
`logs/phase-tmpimage218-*.log`.
