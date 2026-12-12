# TMPIMAGE271 audit — `tmp/phase-*` census #271 (REPORT ONLY)
Lane TMPIMAGE271. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage271/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage271-*.log`.
Harness: `scripts/test-tmpimage271.py`.
Sources read: `TMPIMAGE270-AUDIT.md` (30 dirs excl. own scan, 5 nonzero
  7618566 B depth≤2 / 1366765590 B du, 25 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 9.451h /
  drivers2 10.955h / pack10 9.455h remaining then at
  2026-12-12T10:59:32+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B; DF_FREE_LIVE 6993514496), `ASSETS258-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 20337 at probe below, logs 0, scratch False).
Primary evidence: `logs/phase-tmpimage271-census.log` (probe
  2026-12-12T11:01:09+02:00, cutoff 2026-12-11T11:01:09+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
  logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status198 audit PRESENT 64631 logs 6 scratch False;
release232 audit PRESENT 29422 logs 5 scratch False;
hangsynth184 audit ABSENT logs 0 scratch False;
health248 audit PRESENT 16307 logs 20 scratch False;
assets258 audit PRESENT 20337 logs 0 scratch False;
phoneready48 audit ABSENT logs 0 scratch True;
push296 audit ABSENT logs 2 scratch True;
tmpimage271 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-assets258 phase-hangsynth184 phase-health248 phase-phoneready48 phase-push296 phase-release232 phase-status198 phase-tmpimage271.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 2 of 7 briefed slots excl. own (phase-phoneready48, phase-push296 present; phase-assets258, phase-hangsynth184, phase-health248, phase-release232, phase-status198 no dir at snapshot).
Own `phase-tmpimage271` excluded from counts.
Churn TMPIMAGE270 probe (2026-12-12T10:59:32+02:00) -> this probe scan (2026-12-12T11:01:09+02:00):
`phase-health249`, `phase-phoneready48`, `phase-push296` dirs new at census snapshot scan vs TMPIMAGE270 census scan;
`phase-assets257`, `phase-hangsynth183`, `phase-health248`, `phase-status198` dirs gone vs TMPIMAGE270 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS258 audit PRESENT 20337 at probe (logs 0, scratch False); sibling snapshot-or-absent recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 29 -> 29 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6992601088 at probe
(census log). TMPIMAGE270 probe token 6993514496.
Arithmetic: 7619245-7618566=679
Arithmetic: 1366766269-1366765590=679
Arithmetic: 1367089100-1367088421=679
Arithmetic: 29-30=-1
Arithmetic: 5-5=0
Arithmetic: 24-25=-1
Arithmetic: 0+679=679
Arithmetic: 4105-3426=679
Arithmetic: 1668659+11997+5816676+117808+4105=7619245
Arithmetic: 430722241+929689528+6232587+117808+4105=1366766269
Arithmetic: 1366766269+322831=1367089100
Arithmetic: 6992601088-6993514496=-913408
Arithmetic: 6992601088-6999162880=-6561792
Arithmetic: 6992601088-7006502912=-13901824
Arithmetic: 6992588800-6992601088=-12288
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 1668659+11997+5816676+117808+4105=7619245
Live free vs TMPIMAGE270 probe by -913408 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6992601088 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7619245
- NONZERO_TOTAL_BYTES_DU 1366766269
- ALL_PHASE_DU_TOTAL 1367089100
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6992601088
- DF_FREE_END 6992588800

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-270 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage271` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status198/release232/hangsynth184/health248/assets258/phoneready48/push296 + own — tmp/phase-status198 tmp/phase-release232 tmp/phase-hangsynth184 tmp/phase-health248 tmp/phase-assets258 tmp/phase-phoneready48 tmp/phase-push296 tmp/phase-tmpimage271 — 2 of 7 briefed present at snapshot scan: phoneready48, push296);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-health249).

## Delta vs TMPIMAGE270

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE270:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-health249` (0 zero, ACTIVE-UNKNOWN not briefed), `phase-phoneready48` (0 zero), `phase-push296` (4105 nonzero). Gone vs TMPIMAGE270 census scan: `phase-assets257` (3426 nonzero), `phase-hangsynth183` (0 zero), `phase-health248` (0 zero), `phase-status198` (0 zero). Changed guard/ipa/muperfect: none.
Phase dirs excl. own 30 -> 29 (-1; +3 new (health249, phoneready48, push296) -4 gone (assets257, hangsynth183, health248, status198) = -1; scan snapshot 29, census end 29).
Depth≤2 nonzero total 7618566 -> 7619245 (679; push296 0 -> 4105 (4105),
assets257 3426 -> 0 gone (-3426),
new zero health249/phoneready48 +2 dir, gone zero hangsynth183/health248/status198 -3 dir, net zero -1,
guard/ipa/muperfect delta 0,
net 679).
DU nonzero total 1366765590 -> 1366766269 (679). All-phase du
total 1367088421 -> 1367089100 (679). Zero count 25 -> 24
(depth≤2; new zero health249/phoneready48, gone zero hangsynth183/health248/status198, gone nonzero assets257 +1 zero net plus new nonzero push296 -1 zero net; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS258 audit PRESENT 20337 at probe (logs 0, scratch False at census snapshot); snapshot-or-absent recorded, sibling may churn after. TMPIMAGE270 audit PRESENT (see prior census). Status198 audit PRESENT at probe (64631, logs 6, scratch False); release232 PRESENT at probe (29422, logs 5, scratch False); hangsynth184 ABSENT at probe (logs 0, scratch False); health248 PRESENT at probe (16307, logs 20, scratch False), assets258 PRESENT at probe (20337, logs 0, scratch False); phoneready48 ABSENT at probe (logs 0, scratch True); push296 ABSENT at probe (logs 2, scratch True). Endprobe churn 0 (29 -> 29).
Briefed-ACTIVE absent dirs at scan: tmp/phase-assets258, tmp/phase-hangsynth184, tmp/phase-health248, tmp/phase-release232, tmp/phase-status198 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-phoneready48, tmp/phase-push296.
Guard trio fd10/drivers2/pack10 remaining then 9.451/10.955/9.455 at TMPIMAGE270 probe -> now 9.424/10.928/9.428 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T11:01:09+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.751h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 3.819h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.120h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.368h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.056h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 10.928h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 9.424h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.026h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.026h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.025h) |
| tmp/phase-health249 | 0 | 0 | 0 | 2026-12-12T11:01:04+02:00 | 2026-12-12T11:01:04+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.001h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.025h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 15.306h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.019h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.020h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 12.018h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 9.428h remaining) |
| tmp/phase-phoneready48 | 0 | 0 | 0 | 2026-12-12T11:01:00+02:00 | 2026-12-12T11:01:00+02:00 | ZERO (ACTIVE briefed <24h, 0.002h) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.672h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.570h) |
| tmp/phase-push296 | 4105 | 4105 | 2 | 2026-12-12T11:00:52+02:00 | 2026-12-12T11:00:52+02:00 | ACTIVE briefed (<24h, 0.005h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.970h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.970h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.970h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.969h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.182h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.570h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.670h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.980h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-assets258, tmp/phase-hangsynth184, tmp/phase-health248, tmp/phase-release232, tmp/phase-status198 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-phoneready48, tmp/phase-push296.
Endprobe churn: scan 29 -> census end 29 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS258 sibling audit PRESENT 20337 at probe (logs 0, scratch False at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 2 of 7 briefed slots excl. own at snapshot scan; census end 29 excl. own).
Nonzero depth≤2 total 7619245 B; nonzero `du -sb` total
1366766269 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367089100 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (15.929h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (15.306h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(13.071h old); touch newest 2026-12-11T19:50:13+02:00 (15.182h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T11:01:09+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE270/TMPIMAGE269/TMPRECLAIM1, re-timed live
at probe 2026-12-12T11:01:09+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE270 tokens
(untouched vs TMPIMAGE270); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 9.424 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 10.928 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 9.428 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T11:01:09+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 9.424h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 10.928h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 9.428h remaining). Live depth≤2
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
status198/release232/hangsynth184/health248/assets258/phoneready48/push296/tmpimage271 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE270 hours 9.451/10.955/9.455 at its probe, TMPIMAGE269 hours 9.477/10.981/9.481 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage271.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7619245,
NONZERO_TOTAL_BYTES_DU 1366766269, ALL_PHASE_DU_TOTAL 1367089100,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 9.424/10.928/9.428,
prior 9.451/10.955/9.455,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status198
tmp/phase-release232 tmp/phase-hangsynth184
tmp/phase-health248 tmp/phase-assets258
tmp/phase-phoneready48 tmp/phase-push296
tmp/phase-tmpimage271
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health249
tmp/stockxbl/xbl.elf,
delta arithmetic 7619245-7618566=679,
1366766269-1366765590=679, 1367089100-1367088421=679,
29-30=-1, 5-5=0, 24-25=-1,
6992601088, 6993514496,
-913408, -6561792, -13901824, -12288, 679,
64631, 29422, 16307, 20337, 15.929, 15.306, 15.182, 13.071,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage271-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage271/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage271-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage271-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage271-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage271-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage271.py`,
`logs/phase-tmpimage271-*.log`.
