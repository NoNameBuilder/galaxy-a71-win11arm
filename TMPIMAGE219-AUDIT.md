# TMPIMAGE219 audit — `tmp/phase-*` census #219 (REPORT ONLY)
Lane TMPIMAGE219. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage219/` (census script, removed
at end, verified absent).
Logs: `logs/phase-tmpimage219-*.log`.
Harness: `scripts/test-tmpimage219.py`.
Sources read: `TMPIMAGE218-AUDIT.md` (31 dirs excl. own, 7 nonzero
 7668347 B depth≤2 / 1366815371 B du, 24 zero, stale 0,
 stockxbl keeper 4194304 B; HOLD trio fd10 11.563h /
 drivers2 13.067h / pack10 11.567h remaining then at
 2026-12-12T08:52:50+02:00 probe, crossings TODAY
 2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
 drivers2 / 2026-12-12T20:26:51+02:00 pack10,
 conditional 1366644356 B), `ASSETS210-AUDIT.md` sibling
 snapshot-or-absent (ABSENT at probe below, logs 3, scratch PRESENT).
Primary evidence: `logs/phase-tmpimage219-census.log` (probe
 2026-12-12T08:54:08+02:00, cutoff 2026-12-11T08:54:08+02:00;
 end listdir re-check in same log 2026-12-12T08:54:09+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status168 audit PRESENT 44903 logs 5 scratch ABSENT;
release186 audit PRESENT 30057 logs 6 scratch ABSENT;
hangsynth153 audit ABSENT logs 0 scratch PRESENT;
shafix86 audit PRESENT 3438 logs 3 scratch ABSENT;
assets210 audit ABSENT logs 3 scratch PRESENT;
stocksess38 audit PRESENT 14097 logs 0 scratch PRESENT;
push261 audit ABSENT logs 1 scratch PRESENT;
tmpimage219 audit ABSENT logs 1 scratch PRESENT;
tmpimage218 audit PRESENT 21188 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status168 phase-release186 phase-hangsynth153 phase-shafix86 phase-assets210 phase-stocksess38 phase-push261 phase-tmpimage219.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 4 of 7 briefed slots excl. own (phase-assets210, phase-hangsynth153, phase-push261, phase-stocksess38 present; phase-status168, phase-release186, phase-shafix86 no dir at snapshot).
Own `phase-tmpimage219` excluded from counts.
Churn TMPIMAGE218 probe (2026-12-12T08:52:50+02:00) -> this probe scan (2026-12-12T08:54:08+02:00):
`phase-assets209`, `phase-hangsynth152`, `phase-health201`, `phase-release186`, `phase-status168` dirs gone vs TMPIMAGE218 census;
`phase-assets210`, `phase-hangsynth153`, `phase-push261`, `phase-stocksess38` dirs new at census snapshot vs TMPIMAGE218 census (next-generation lanes);
guard trio + ipa + muperfect unchanged;
ASSETS210 audit ABSENT at probe (logs 3, scratch PRESENT); snapshot-or-absent, may churn after probe — snapshot only.
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T08:54:08+02:00 -> 2026-12-12T08:54:09+02:00: dir list 30 -> 30 excl. own (+0, listdir only, no sizes);
sibling snapshots probe vs endprobe identical.
Endprobe siblings: status168 audit PRESENT 44903 logs 5 scratch ABSENT; release186 audit PRESENT 30057 logs 6 scratch ABSENT; hangsynth153 audit ABSENT logs 0 scratch PRESENT; shafix86 audit PRESENT 3438 logs 3 scratch ABSENT; assets210 audit ABSENT logs 3 scratch PRESENT; stocksess38 audit PRESENT 14097 logs 0 scratch PRESENT; push261 audit ABSENT logs 1 scratch PRESENT; tmpimage219 audit ABSENT logs 1 scratch PRESENT; tmpimage218 audit PRESENT 21188 logs 6 scratch ABSENT.
Disk watch: census-live DF_FREE_LIVE 7516893184 at probe
(census log). TMPIMAGE218 probe token 7522009088.
Arithmetic: 7516893184-7522009088=-5115904
Arithmetic: 7619896-7668347=-48451
Arithmetic: 1366766920-1366815371=-48451
Arithmetic: 1367089751-1367138202=-48451
Arithmetic: 30-31=-1
Arithmetic: 6-7=-1
Arithmetic: 24-24=0
Arithmetic: 7668347-16138-32259-4810+2868+1888=7619896
Arithmetic: -16138-32259-4810=-53207
Arithmetic: 2868+1888=4756
Arithmetic: 4756-53207=-48451
Arithmetic: 11997+1668659+117808+2868+1888+5816676=7619896
Arithmetic: 430722241+929689528+117808+2868+1888+6232587=1366766920
Arithmetic: 1366766920+322831=1367089751
Live free vs TMPIMAGE218 probe by -5115904 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7516893184 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7619896
- NONZERO_TOTAL_BYTES_DU 1366766920
- ALL_PHASE_DU_TOTAL 1367089751
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7516893184

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-218 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage219` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status168/release186/hangsynth153/shafix86/assets210/stocksess38/push261 + own — tmp/phase-status168 tmp/phase-release186 tmp/phase-hangsynth153 tmp/phase-shafix86 tmp/phase-assets210 tmp/phase-stocksess38 tmp/phase-push261 tmp/phase-tmpimage219 — 4 of 7 briefed present at snapshot scan: assets210, hangsynth153, push261, stocksess38);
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

## Delta vs TMPIMAGE218

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE218:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE218 census scan: `phase-assets209`, `phase-hangsynth152`, `phase-health201`, `phase-release186`, `phase-status168`.
New at census snapshot scan: `phase-assets210`, `phase-hangsynth153`, `phase-push261`, `phase-stocksess38`.
Phase dirs excl. own 31 -> 30 (-1; +4 new (assets210, hangsynth153, push261, stocksess38) -5 gone (assets209, hangsynth152, health201, release186, status168) = -1; scan snapshot 30, endprobe 30).
Depth≤2 nonzero total 7668347 -> 7619896 (-48451; gone nonzero -53207 (assets209 16138, health201 32259, status168 4810),
new nonzero +4756 (assets210 2868, push261 1888),
gone zero -2 dirs (hangsynth152, release186),
new zero +2 dirs (hangsynth153, stocksess38),
guard/ipa/muperfect delta 0,
net -48451).
Arithmetic: 7619896-7668347=-48451
Arithmetic: 1366766920-1366815371=-48451
Arithmetic: 1367089751-1367138202=-48451
Arithmetic: 30-31=-1
Arithmetic: 6-7=-1
Arithmetic: 24-24=0
Arithmetic: 7668347-16138-32259-4810+2868+1888=7619896
DU nonzero total 1366815371 -> 1366766920 (-48451). All-phase du
total 1367138202 -> 1367089751 (-48451). Zero count 24 -> 24
(depth≤2; gone zero hangsynth152/release186, gone nonzero assets209/health201/status168, new zero hangsynth153/stocksess38, new nonzero assets210/push261).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS210 audit ABSENT at probe, scratch PRESENT at both census snapshots; snapshot-or-absent recorded, sibling may churn after. TMPIMAGE218 audit PRESENT at probe (21188 B, logs 6, scratch ABSENT). Status168 audit PRESENT 44903, release186 PRESENT 30057, hangsynth153 ABSENT, shafix86 PRESENT 3438, stocksess38 PRESENT 14097, push261 ABSENT at probe.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T08:54:08+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.634h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.702h) |
| tmp/phase-assets210 | 2868 | 2868 | 1 | 2026-12-12T08:53:43+02:00 | 2026-12-12T08:53:43+02:00 | ACTIVE briefed (<24h, 0.007h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.003h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.251h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.939h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.046h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 11.541h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.909h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.909h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.908h) |
| tmp/phase-hangsynth153 | 0 | 0 | 0 | 2026-12-12T08:53:58+02:00 | 2026-12-12T08:53:58+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.003h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.908h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 13.189h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.902h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.903h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.901h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 11.545h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.555h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.453h) |
| tmp/phase-push261 | 1888 | 1888 | 1 | 2026-12-12T08:53:48+02:00 | 2026-12-12T08:53:48+02:00 | ACTIVE briefed (<24h, 0.006h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.854h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.853h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.853h) |
| tmp/phase-stocksess38 | 0 | 0 | 0 | 2026-12-12T08:53:49+02:00 | 2026-12-12T08:53:49+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.005h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.853h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.065h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.453h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.553h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.863h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status168, tmp/phase-release186, tmp/phase-shafix86 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets210, tmp/phase-hangsynth153, tmp/phase-push261, tmp/phase-stocksess38.
Endprobe churn: +0 30 -> 30 excl. own (listdir only); sibling snapshots probe vs endprobe identical.
ASSETS210 sibling audit ABSENT at probe (logs 3, scratch PRESENT at both census snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 4 of 7 briefed slots excl. own at snapshot scan; endprobe 30 excl. own).
Nonzero depth≤2 total 7619896 B; nonzero `du -sb` total
1366766920 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367089751 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (13.812h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (13.189h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(10.954h old); touch newest 2026-12-11T19:50:13+02:00 (13.065h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:54:08+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE218/TMPIMAGE217/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:54:08+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE218 tokens
(untouched vs TMPIMAGE218); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 11.541 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.046 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 11.545 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:54:08+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 11.541h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.046h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 11.545h remaining). Live depth≤2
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
status168/release186/hangsynth153/shafix86/assets210/stocksess38/push261/tmpimage219 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE218 hours 11.563/13.067/11.567 at its probe, TMPIMAGE217 hours 11.607/13.112/11.611 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage219.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7619896,
NONZERO_TOTAL_BYTES_DU 1366766920, ALL_PHASE_DU_TOTAL 1367089751,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 11.541/13.046/11.545,
prior 11.563/13.067/11.567,
prior2 11.607/13.112/11.611,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status168
tmp/phase-release186 tmp/phase-hangsynth153
tmp/phase-shafix86 tmp/phase-assets210
tmp/phase-stocksess38 tmp/phase-push261
tmp/phase-tmpimage219
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/phase-assets209 tmp/phase-hangsynth152
tmp/phase-health201
tmp/stockxbl/xbl.elf,
delta arithmetic 7619896-7668347=-48451,
1366766920-1366815371=-48451, 1367089751-1367138202=-48451,
30-31=-1, 6-7=-1, 24-24=0,
7516893184, 7522009088,
-5115904, -48451, 13.812, 13.189, 13.065, 10.954,
44903, 30057, 3438, 14097, 21188, 2868, 1888, 16138, 32259, 4810,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage219-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage219/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage219-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage219-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage219-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage219-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage219.py`,
`logs/phase-tmpimage219-*.log`.
