# TMPIMAGE267 audit — `tmp/phase-*` census #267 (REPORT ONLY)
Lane TMPIMAGE267. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage267/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage267-*.log`.
Harness: `scripts/test-tmpimage267.py`.
Sources read: `TMPIMAGE266-AUDIT.md` (31 dirs excl. own scan, 6 nonzero
  7622135 B depth≤2 / 1366769159 B du, 25 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 9.553h /
  drivers2 11.057h / pack10 9.557h remaining then at
  2026-12-12T10:53:27+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS255-AUDIT.md` sibling
  snapshot-or-absent (ABSENT at probe below, logs 0, scratch True).
Primary evidence: `logs/phase-tmpimage267-census.log` (probe
  2026-12-12T10:54:42+02:00, cutoff 2026-12-11T10:54:42+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
  logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status196 audit PRESENT 61145 logs 2 scratch True;
release229 audit ABSENT logs 0 scratch False;
hangsynth181 audit ABSENT logs 1 scratch True;
health245 audit PRESENT 16984 logs 19 scratch False;
assets255 audit ABSENT logs 0 scratch True;
stockready50 audit PRESENT 10859 logs 6 scratch False;
push294 audit ABSENT logs 1 scratch True;
tmpimage267 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-assets255 phase-hangsynth181 phase-health245 phase-push294 phase-release229 phase-status196 phase-stockready50 phase-tmpimage267.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 4 of 7 briefed slots excl. own (phase-assets255, phase-hangsynth181, phase-push294, phase-status196 present; phase-health245, phase-release229, phase-stockready50 no dir at snapshot).
Own `phase-tmpimage267` excluded from counts.
Churn TMPIMAGE266 probe (2026-12-12T10:53:27+02:00) -> this probe scan (2026-12-12T10:54:42+02:00):
`phase-assets255`, `phase-hangsynth181`, `phase-push294` dirs new at census snapshot scan vs TMPIMAGE266 census scan;
`phase-assets254`, `phase-health245`, `phase-push293`, `phase-release228` dirs gone vs TMPIMAGE266 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS255 audit ABSENT at probe (logs 0, scratch True); sibling snapshot-or-absent recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 30 -> 30 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 7014395904 at probe
(census log). TMPIMAGE266 probe token 7026245632.
Arithmetic: 7615140-7622135=-6995
Arithmetic: 1366762164-1366769159=-6995
Arithmetic: 1367084995-1367091990=-6995
Arithmetic: 30-31=-1
Arithmetic: 4-6=-2
Arithmetic: 26-25=1
Arithmetic: 3275+3720=6995
Arithmetic: 0-6995=-6995
Arithmetic: 1668659+11997+5816676+117808=7615140
Arithmetic: 430722241+929689528+6232587+117808=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 7014395904-7026245632=-11849728
Arithmetic: 7014293504-7014395904=-102400
Arithmetic: 7014293504-7026245632=-11952128
Arithmetic: 7014293504-7026077696=-11784192
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 1668659+11997+5816676+117808+3275+3720=7622135
Live free vs TMPIMAGE266 probe by -11849728 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7014395904 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 26
- NONZERO_TOTAL_BYTES_DEPTH2 7615140
- NONZERO_TOTAL_BYTES_DU 1366762164
- ALL_PHASE_DU_TOTAL 1367084995
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7014395904
- DF_FREE_END 7014293504

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-266 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (26; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage267` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status196/release229/hangsynth181/health245/assets255/stockready50/push294 + own — tmp/phase-status196 tmp/phase-release229 tmp/phase-hangsynth181 tmp/phase-health245 tmp/phase-assets255 tmp/phase-stockready50 tmp/phase-push294 tmp/phase-tmpimage267 — 4 of 7 briefed present at snapshot scan: assets255, hangsynth181, push294, status196);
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

## Delta vs TMPIMAGE266

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE266:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets255` (0 zero), `phase-hangsynth181` (0 zero), `phase-push294` (0 zero). Gone vs TMPIMAGE266 census scan: `phase-assets254` (3275 nonzero), `phase-health245` (0 zero), `phase-push293` (3720 nonzero), `phase-release228` (0 zero).
Phase dirs excl. own 31 -> 30 (-1; +3 new (assets255, hangsynth181, push294) -4 gone (assets254, health245, push293, release228) = -1; scan snapshot 30, census end 30).
Depth≤2 nonzero total 7622135 -> 7615140 (-6995; assets255 0 -> 0 (0),
push294 0 -> 0 (0),
gone assets254 -3275, push293 -3720, health245 -0, release228 -0,
new zero +3 dir (assets255, hangsynth181, push294),
gone zero -2 dir, gone nonzero -2 dir, net zero +1, net nonzero -2,
guard/ipa/muperfect delta 0,
net -6995).
DU nonzero total 1366769159 -> 1366762164 (-6995). All-phase du
total 1367091990 -> 1367084995 (-6995). Zero count 25 -> 26
(depth≤2; new zero assets255/hangsynth181/push294, gone zero health245/release228, gone nonzero assets254/push293).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS255 audit ABSENT at probe (logs 0, scratch True at census snapshot); snapshot-or-absent recorded, sibling may churn after. TMPIMAGE266 audit PRESENT (see prior census). Status196 audit PRESENT at probe (61145, logs 2, scratch True); release229 ABSENT at probe (logs 0, scratch False); hangsynth181 ABSENT at probe (logs 1, scratch True); health245 PRESENT at probe (16984, logs 19, scratch False), assets255 ABSENT at probe (logs 0, scratch True); stockready50 PRESENT at probe (10859, logs 6, scratch False); push294 ABSENT at probe (logs 1, scratch True). Endprobe churn 0 (30 -> 30).
Briefed-ACTIVE absent dirs at scan: tmp/phase-health245, tmp/phase-release229, tmp/phase-stockready50 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets255, tmp/phase-hangsynth181, tmp/phase-push294, tmp/phase-status196.
Guard trio fd10/drivers2/pack10 remaining then 9.553/11.057/9.557 at TMPIMAGE266 probe -> now 9.532/11.036/9.536 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T10:54:42+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.643h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 3.711h) |
| tmp/phase-assets255 | 0 | 0 | 0 | 2026-12-12T10:54:42+02:00 | 2026-12-12T10:54:42+02:00 | ZERO (ACTIVE briefed <24h, 0.000h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.012h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.260h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.948h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 11.036h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 9.532h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.918h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.918h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.917h) |
| tmp/phase-hangsynth181 | 0 | 0 | 0 | 2026-12-12T10:53:40+02:00 | 2026-12-12T10:53:40+02:00 | ZERO (ACTIVE briefed <24h, 0.017h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.917h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 15.199h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.911h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.912h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 11.911h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 9.536h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.564h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.462h) |
| tmp/phase-push294 | 0 | 0 | 0 | 2026-12-12T10:54:03+02:00 | 2026-12-12T10:54:03+02:00 | ZERO (ACTIVE briefed <24h, 0.011h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.863h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.863h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.862h) |
| tmp/phase-status196 | 0 | 0 | 0 | 2026-12-12T10:53:10+02:00 | 2026-12-12T10:53:10+02:00 | ZERO (ACTIVE briefed <24h, 0.025h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.862h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.075h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.462h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.562h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.872h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-health245, tmp/phase-release229, tmp/phase-stockready50 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets255, tmp/phase-hangsynth181, tmp/phase-push294, tmp/phase-status196.
Endprobe churn: scan 30 -> census end 30 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS255 sibling audit ABSENT at probe (logs 0, scratch True at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 26 depth≤2; briefed-ACTIVE dirs present
 4 of 7 briefed slots excl. own at snapshot scan; census end 30 excl. own).
Nonzero depth≤2 total 7615140 B; nonzero `du -sb` total
1366762164 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367084995 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (15.821h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (15.199h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(12.964h old); touch newest 2026-12-11T19:50:13+02:00 (15.075h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T10:54:42+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE266/TMPIMAGE265/TMPRECLAIM1, re-timed live
at probe 2026-12-12T10:54:42+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE266 tokens
(untouched vs TMPIMAGE266); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 9.532 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 11.036 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 9.536 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T10:54:42+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 9.532h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 11.036h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 9.536h remaining). Live depth≤2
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
status196/release229/hangsynth181/health245/assets255/stockready50/push294/tmpimage267 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE266 hours 9.553/11.057/9.557 at its probe, TMPIMAGE265 hours 9.598/11.102/9.602 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage267.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 26 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7615140,
NONZERO_TOTAL_BYTES_DU 1366762164, ALL_PHASE_DU_TOTAL 1367084995,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 9.532/11.036/9.536,
prior 9.553/11.057/9.557,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status196
tmp/phase-release229 tmp/phase-hangsynth181
tmp/phase-health245 tmp/phase-assets255
tmp/phase-stockready50 tmp/phase-push294
tmp/phase-tmpimage267
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7615140-7622135=-6995,
1366762164-1366769159=-6995, 1367084995-1367091990=-6995,
30-31=-1, 4-6=-2, 26-25=1,
7014395904, 7026245632,
-11849728, -102400, -11952128, -11784192, -6995,
61145, 16984, 10859, 15.821, 15.199, 15.075, 12.964,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage267-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage267/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage267-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage267-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage267-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage267-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage267.py`,
`logs/phase-tmpimage267-*.log`.
