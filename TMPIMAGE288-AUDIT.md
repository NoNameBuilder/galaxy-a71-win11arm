# TMPIMAGE288 audit — `tmp/phase-*` census #288 (REPORT ONLY)
Lane TMPIMAGE288. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage288/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage288-*.log`.
Harness: `scripts/test-tmpimage288.py`.
Sources read: `TMPIMAGE287-AUDIT.md` (30 dirs excl. own scan, 6 nonzero
7619369 B depth≤2 / 1366766393 B du, 24 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.876h /
drivers2 9.381h / pack10 7.880h remaining then at
2026-12-12T12:34:02+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6478135296 at TMPIMAGE287),
`ASSETS275-AUDIT.md` sibling snapshot-or-absent ABSENT at probe below (logs 0, scratch False).
Primary evidence: `logs/phase-tmpimage288-census.log` (probe
2026-12-12T12:36:27+02:00, cutoff 2026-12-11T12:36:27+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status208 audit PRESENT 57075 logs 3 scratch True;
release250 audit PRESENT 30103 logs 0 scratch False;
hangsynth195 audit ABSENT logs 1 scratch True;
health266 audit ABSENT logs 18 scratch True;
assets275 audit ABSENT logs 0 scratch False;
photorec50 audit PRESENT 12692 logs 6 scratch False;
push307 audit ABSENT logs 1 scratch True;
tmpimage288 audit ABSENT logs 1 scratch True (own census log at probe).
ACTIVE_NAMES phase-status208 phase-release250 phase-hangsynth195 phase-health266 phase-assets275 phase-photorec50 phase-push307 phase-tmpimage288.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed slots excl. own (phase-status208, phase-hangsynth195, phase-health266, phase-push307 present; phase-release250, phase-assets275, phase-photorec50 no dir at snapshot).
Own `phase-tmpimage288` excluded from counts.
Churn TMPIMAGE287 probe (2026-12-12T12:34:02+02:00) -> this probe scan (2026-12-12T12:36:27+02:00):
`phase-hangsynth195`, `phase-health266`, `phase-push307` dirs new at census snapshot scan vs TMPIMAGE287 census scan;
`phase-devsess52`, `phase-health265`, `phase-push306` dirs gone vs TMPIMAGE287 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS275 audit ABSENT at probe (logs 0, scratch False); sibling snapshot recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 30 -> 30 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6454214656 at probe
(census log). TMPIMAGE287 probe token 6478135296.
DF_FREE_END 6454214656 at census end (churn during census).
Arithmetic: 7669879-7619369=50510
Arithmetic: 1366816903-1366766393=50510
Arithmetic: 1367139734-1367089224=50510
Arithmetic: 30-30=0
Arithmetic: 6-6=0
Arithmetic: 24-24=0
Arithmetic: 51469+3270-3517-712=50510
Arithmetic: 1668659+11997+5816676+117808+51469+3270=7669879
Arithmetic: 929689528+430722241+6232587+117808+51469+3270=1366816903
Arithmetic: 1366816903+322831=1367139734
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+51469=1366813633
Arithmetic: 1366813633+3270=1366816903
Arithmetic: 6454214656-6478135296=-23920640
Arithmetic: 6454214656-6454214656=0
Arithmetic: 6454214656-6476963840=-22749184
Arithmetic: 7.876-7.836=0.040
Arithmetic: 9.381-9.340=0.041
Arithmetic: 7.880-7.840=0.040
Live free vs TMPIMAGE287 probe by -23920640 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6454214656 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7669879
- NONZERO_TOTAL_BYTES_DU 1366816903
- ALL_PHASE_DU_TOTAL 1367139734
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6454214656
- DF_FREE_END 6454214656

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-287 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage288` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status208/release250/hangsynth195/health266/assets275/photorec50/push307 + own — tmp/phase-status208 tmp/phase-release250 tmp/phase-hangsynth195 tmp/phase-health266 tmp/phase-assets275 tmp/phase-photorec50 tmp/phase-push307 tmp/phase-tmpimage288 — 4 of 7 briefed present at snapshot scan: status208, hangsynth195, health266, push307);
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

## Delta vs TMPIMAGE287

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE287:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-hangsynth195` (51469 nonzero, ACTIVE briefed), `phase-health266` (3270 nonzero, ACTIVE briefed), `phase-push307` (0 zero, ACTIVE briefed). Gone vs TMPIMAGE287 census scan: `phase-devsess52` (3517 nonzero), `phase-health265` (0 zero), `phase-push306` (712 nonzero). Changed among survivors: none noted (guard trio/ipa/muperfect exact; other survivors zero unchanged).
Phase dirs excl. own 30 -> 30 (+0; +3 new (hangsynth195, health266, push307) -3 gone (devsess52, health265, push306) = +0; scan snapshot 30, census end 30).
Depth≤2 nonzero total 7619369 -> 7669879 (+50510; hangsynth195 0 -> 51469 new, health266 0 -> 3270 new, devsess52 3517 -> gone, push306 712 -> gone, new nonzero +2 dir, gone nonzero -2 dir, net nonzero +0 (6 -> 6), net zero +0 (24 -> 24), guard/ipa/muperfect delta 0, net +50510).
DU nonzero total 1366766393 -> 1366816903 (+50510). All-phase du
total 1367089224 -> 1367139734 (+50510). Zero count 24 -> 24
(depth≤2; gone zero health265 -1 zero, new zero push307 +1 zero, new nonzero hangsynth195/health266 no zero effect, gone nonzero devsess52/push306 -2 nonzero no zero effect, net +0; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS275 audit ABSENT at probe (logs 0, scratch False at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE287 audit PRESENT (see prior census). Status208 PRESENT at probe (57075, logs 3, scratch True); release250 PRESENT at probe (30103, logs 0, scratch False); hangsynth195 ABSENT at probe (logs 1, scratch True); health266 ABSENT at probe (logs 18, scratch True); assets275 ABSENT at probe (logs 0, scratch False); photorec50 PRESENT at probe (12692, logs 6, scratch False); push307 ABSENT at probe (logs 1, scratch True). Endprobe churn +0 (30 -> 30).
Briefed-ACTIVE absent dirs at scan: tmp/phase-release250, tmp/phase-assets275, tmp/phase-photorec50 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status208, tmp/phase-hangsynth195, tmp/phase-health266, tmp/phase-push307.
Guard trio fd10/drivers2/pack10 remaining then 7.876/9.381/7.880 at TMPIMAGE287 probe -> now 7.836/9.340/7.840 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:36:27+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.339h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.407h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.708h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.956h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.644h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.340h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.836h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.614h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.614h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.613h) |
| tmp/phase-hangsynth195 | 51469 | 51469 | 1 | 2026-12-12T12:35:14+02:00 | 2026-12-12T12:36:01+02:00 | ACTIVE briefed (<24h, 0.007h) |
| tmp/phase-health266 | 3270 | 3270 | 1 | 2026-12-12T12:36:06+02:00 | 2026-12-12T12:36:06+02:00 | ACTIVE briefed (<24h, 0.006h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.613h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 16.894h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.607h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.608h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.607h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.840h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.260h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.158h) |
| tmp/phase-push307 | 0 | 0 | 0 | 2026-12-12T12:36:03+02:00 | 2026-12-12T12:36:03+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.006h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.559h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.559h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.558h) |
| tmp/phase-status208 | 0 | 0 | 0 | 2026-12-12T12:32:57+02:00 | 2026-12-12T12:32:57+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.058h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.558h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.771h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.158h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.258h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.568h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release250, tmp/phase-assets275, tmp/phase-photorec50 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status208, tmp/phase-hangsynth195, tmp/phase-health266, tmp/phase-push307.
Endprobe churn: scan 30 -> census end 30 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS275 sibling audit ABSENT at probe (logs 0, scratch False at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
4 of 7 briefed slots excl. own at snapshot scan; census end 30 excl. own).
Nonzero depth≤2 total 7669879 B; nonzero `du -sb` total
1366816903 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367139734 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.517h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (16.894h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.660h old); touch newest 2026-12-11T19:50:13+02:00 (16.771h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:36:27+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE287/TMPIMAGE286/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:36:27+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE287 tokens
(untouched vs TMPIMAGE287); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.836 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.340 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.840 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:36:27+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.836h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 9.340h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 7.840h remaining). Live depth≤2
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
status208/release250/hangsynth195/health266/assets275/photorec50/push307/tmpimage288 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE287 hours 7.876/9.381/7.880 at its probe, TMPIMAGE286 hours 7.900/9.404/7.904 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage288.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7669879,
NONZERO_TOTAL_BYTES_DU 1366816903, ALL_PHASE_DU_TOTAL 1367139734,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.836/9.340/7.840,
prior 7.876/9.381/7.880,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status208
tmp/phase-release250 tmp/phase-hangsynth195
tmp/phase-health266 tmp/phase-assets275
tmp/phase-photorec50 tmp/phase-push307
tmp/phase-tmpimage288
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/phase-hangsynth195 tmp/phase-health266 tmp/phase-push307 tmp/phase-status208
tmp/phase-devsess52 tmp/phase-health265 tmp/phase-push306
tmp/stockxbl/xbl.elf,
delta arithmetic 7669879-7619369=50510,
1366816903-1366766393=50510, 1367139734-1367089224=50510,
30-30=0, 6-6=0, 24-24=0,
6454214656, 6478135296,
-23920640, -22749184, 0,
51469, 3270, 3517, 712, 57075, 30103, 12692, 17.517, 16.894, 16.771, 14.660,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage288-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage288/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage288-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage288-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage288-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage288-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage288.py`,
`logs/phase-tmpimage288-*.log`.
