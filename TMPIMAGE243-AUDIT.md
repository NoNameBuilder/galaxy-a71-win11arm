# TMPIMAGE243 audit — `tmp/phase-*` census #243 (REPORT ONLY)
Lane TMPIMAGE243. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage243/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage243-*.log`.
Harness: `scripts/test-tmpimage243.py`.
Sources read: `TMPIMAGE242-AUDIT.md` (29 dirs excl. own scan, 5 nonzero
  7644598 B depth≤2 / 1366791622 B du, 24 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 10.363h /
  drivers2 11.867h / pack10 10.367h remaining then at
  2026-12-12T10:04:49+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS233-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 36118 at probe below, logs 10, scratch ABSENT).
Primary evidence: `logs/phase-tmpimage243-census.log` (probe
 2026-12-12T10:07:01+02:00, cutoff 2026-12-11T10:07:01+02:00;
 end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status182 audit 60001 logs 6 scratch ABSENT;
release207 audit ABSENT logs 1 scratch PRESENT;
hangsynth167 audit ABSENT logs 2 scratch ABSENT;
health223 audit ABSENT logs 15 scratch PRESENT;
assets233 audit 36118 logs 10 scratch ABSENT;
stockready45 audit 9593 logs 4 scratch ABSENT;
push279 audit 4345 logs 8 scratch ABSENT;
tmpimage243 audit ABSENT logs 1 scratch PRESENT;
tmpimage242 audit 20460 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status182 phase-release207 phase-hangsynth167 phase-health223 phase-assets233 phase-stockready45 phase-push279 phase-tmpimage243.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 2 of 7 briefed slots excl. own (phase-health223, phase-release207 present; phase-status182, phase-hangsynth167, phase-assets233, phase-stockready45, phase-push279 no dir at snapshot).
Own `phase-tmpimage243` excluded from counts.
Churn TMPIMAGE242 probe (2026-12-12T10:04:49+02:00) -> this probe scan (2026-12-12T10:07:01+02:00):
`phase-assets232`, `phase-health222`, `phase-push279` dirs gone vs TMPIMAGE242 census scan;
`phase-health223`, `phase-release207` dirs new at census snapshot scan vs TMPIMAGE242 census scan;
`phase-assets233`, `phase-hangsynth167` dirs seen pre-probe then absent at snapshot (volatile);
`tmp/phase-release206` (TMPIMAGE242 endprobe-added) absent at this snapshot;
guard trio + ipa + muperfect unchanged;
ASSETS233 audit PRESENT 36118 at probe (logs 10, scratch ABSENT; snapshot only, may churn after probe).
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 28 -> 28 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 7337414656 at probe
(census log). TMPIMAGE242 probe token 7350923264.
Arithmetic: 7337414656-7350923264=-13508608
Arithmetic: 7337394176-7350382592=-12988416
Arithmetic: 7337394176-7350923264=-13529088
Arithmetic: 7617943-7644598=-26655
Arithmetic: 1366764967-1366791622=-26655
Arithmetic: 1367087798-1367114453=-26655
Arithmetic: 28-29=-1
Arithmetic: 5-5=0
Arithmetic: 23-24=-1
Arithmetic: 2803-29458=-26655
Arithmetic: 11997+1668659+2803+117808+5816676=7617943
Arithmetic: 430722241+929689528+2803+117808+6232587=1366764967
Arithmetic: 1366764967+322831=1367087798
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE242 probe by -13508608 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7337414656 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7617943
- NONZERO_TOTAL_BYTES_DU 1366764967
- ALL_PHASE_DU_TOTAL 1367087798
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7337414656
- DF_FREE_END 7337394176

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-242 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage243` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status182/release207/hangsynth167/health223/assets233/stockready45/push279 + own — tmp/phase-status182 tmp/phase-release207 tmp/phase-hangsynth167 tmp/phase-health223 tmp/phase-assets233 tmp/phase-stockready45 tmp/phase-push279 tmp/phase-tmpimage243 — 2 of 7 briefed present at snapshot scan: health223, release207);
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

## Delta vs TMPIMAGE242

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE242:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE242 census scan: `phase-assets232`, `phase-health222`, `phase-push279`.
New at census snapshot scan: `phase-health223`, `phase-release207`.
Intermediate volatile: `phase-assets233`, `phase-hangsynth167` present pre-probe, absent at snapshot.
Phase dirs excl. own 29 -> 28 (-1; +2 new (health223, release207) -3 gone (assets232, health222, push279) = -1; scan snapshot 28, census end 28).
Depth≤2 nonzero total 7644598 -> 7617943 (-26655; new nonzero +2803 (health223 2803),
gone nonzero -29458 (assets232 29458),
new zero +1 dirs (release207),
gone zero -2 dirs (health222, push279),
guard/ipa/muperfect delta 0,
net -26655).
Arithmetic: 7617943-7644598=-26655
Arithmetic: 1366764967-1366791622=-26655
Arithmetic: 1367087798-1367114453=-26655
Arithmetic: 28-29=-1
Arithmetic: 5-5=0
Arithmetic: 23-24=-1
DU nonzero total 1366791622 -> 1366764967 (-26655). All-phase du
total 1367114453 -> 1367087798 (-26655). Zero count 24 -> 23
(depth≤2; gone nonzero assets232, gone zero health222/push279, new nonzero health223, new zero release207).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS233 audit PRESENT 36118 at probe, logs 10, scratch ABSENT at census snapshot; snapshot-or-absent recorded, sibling may churn after. TMPIMAGE242 audit PRESENT at probe (20460 B, logs 6, scratch ABSENT). Status182 audit PRESENT 60001, stockready45 PRESENT 9593, push279 PRESENT 4345 at probe; release207 ABSENT at probe; hangsynth167 ABSENT at probe; health223 ABSENT at probe; assets233 PRESENT at probe. Endprobe churn 0 (28 -> 28).
Briefed-ACTIVE absent dirs at scan: tmp/phase-status182, tmp/phase-hangsynth167, tmp/phase-assets233, tmp/phase-stockready45, tmp/phase-push279 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-health223, tmp/phase-release207.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T10:07:01+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.848h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 2.917h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.218h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.465h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.154h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 11.831h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 10.327h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.124h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.123h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.122h) |
| tmp/phase-health223 | 2803 | 2803 | 1 | 2026-12-12T10:05:57+02:00 | 2026-12-12T10:06:04+02:00 | ACTIVE briefed nonzero (<24h, 0.016h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.122h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 14.404h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.116h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.118h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 11.116h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 10.331h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.769h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.667h) |
| tmp/phase-release207 | 0 | 0 | 0 | 2026-12-12T10:06:57+02:00 | 2026-12-12T10:06:57+02:00 | ZERO (ACTIVE briefed zero <24h, 0.001h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.068h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.068h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.068h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.067h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.280h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.667h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.768h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.077h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status182, tmp/phase-hangsynth167, tmp/phase-assets233, tmp/phase-stockready45, tmp/phase-push279 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-health223, tmp/phase-release207.
Endprobe churn: scan 28 -> census end 28 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS233 sibling audit PRESENT 36118 at probe (logs 10, scratch ABSENT at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
 2 of 7 briefed slots excl. own at snapshot scan; census end 28 excl. own).
Nonzero depth≤2 total 7617943 B; nonzero `du -sb` total
1366764967 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367087798 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (15.026h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (14.404h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(12.169h old); touch newest 2026-12-11T19:50:13+02:00 (14.280h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T10:07:01+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE242/TMPIMAGE241/TMPRECLAIM1, re-timed live
at probe 2026-12-12T10:07:01+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE242 tokens
(untouched vs TMPIMAGE242); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 10.327 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 11.831 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 10.331 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T10:07:01+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 10.327h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 11.831h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 10.331h remaining). Live depth≤2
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
status182/release207/hangsynth167/health223/assets233/stockready45/push279/tmpimage243 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE242 hours 10.363/11.867/10.367 at its probe, TMPIMAGE241 hours 10.416/11.920/10.420 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage243.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7617943,
NONZERO_TOTAL_BYTES_DU 1366764967, ALL_PHASE_DU_TOTAL 1367087798,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 10.327/11.831/10.331,
prior 10.363/11.867/10.367,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status182
tmp/phase-release207 tmp/phase-hangsynth167
tmp/phase-health223 tmp/phase-assets233
tmp/phase-stockready45 tmp/phase-push279
tmp/phase-tmpimage243
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health223
tmp/phase-release207 tmp/phase-assets232
tmp/phase-health222 tmp/phase-push279
tmp/phase-release206
tmp/stockxbl/xbl.elf,
delta arithmetic 7617943-7644598=-26655,
1366764967-1366791622=-26655, 1367087798-1367114453=-26655,
28-29=-1, 5-5=0, 23-24=-1,
7337414656, 7350923264, 7337394176, 7350382592,
-13508608, -12988416, -13529088, -26655, 2803, 29458, 20460, 60001, 9593, 4345, 36118, 15.026, 14.404, 14.280, 12.169,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage243-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage243/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage243-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage243-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage243-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage243-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage243.py`,
`logs/phase-tmpimage243-*.log`.
