# TMPIMAGE209 audit — `tmp/phase-*` census #209 (REPORT ONLY)
Lane TMPIMAGE209. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage209/` (census script, removed
at end, verified absent).
Logs: `logs/phase-tmpimage209-*.log`.
Harness: `scripts/test-tmpimage209.py`.
Sources read: `TMPIMAGE208-AUDIT.md` (30 dirs excl. own, 5 nonzero
 7618858 B depth≤2 / 1366765882 B du, 25 zero, stale 0,
 stockxbl keeper 4194304 B; HOLD trio fd10 11.890h /
 drivers2 13.394h / pack10 11.894h remaining then at
 2026-12-12T08:33:12+02:00 probe, crossings TODAY
 2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
 drivers2 / 2026-12-12T20:26:51+02:00 pack10,
 conditional 1366644356 B), `ASSETS202-AUDIT.md` sibling
 snapshot-or-absent (PRESENT at probe 26667 B, logs 4, scratch PRESENT; see below).
Primary evidence: `logs/phase-tmpimage209-census.log` (probe
 2026-12-12T08:35:18+02:00, cutoff 2026-12-11T08:35:18+02:00;
 end listdir re-check in same log 2026-12-12T08:35:19+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status161 audit ABSENT logs 1 scratch PRESENT;
release179 audit ABSENT logs 0 scratch ABSENT;
hangsynth147 audit ABSENT logs 0 scratch PRESENT;
health195 audit ABSENT logs 15 scratch PRESENT;
assets202 audit PRESENT 26667 logs 4 scratch PRESENT;
devsess36 audit PRESENT 19731 logs 2 scratch PRESENT;
push255 audit ABSENT logs 1 scratch PRESENT;
tmpimage209 audit ABSENT logs 1 scratch PRESENT;
tmpimage208 audit PRESENT 20858 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status161 phase-release179 phase-hangsynth147 phase-health195 phase-assets202 phase-devsess36 phase-push255 phase-tmpimage209.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 6 of 7 briefed slots excl. own (status161, hangsynth147, health195, assets202, devsess36, push255 present; release179 no dir at snapshot).
Own `phase-tmpimage209` excluded from counts.
Churn TMPIMAGE208 probe (2026-12-12T08:33:12+02:00) -> this probe scan (2026-12-12T08:35:18+02:00):
`phase-health194`, `phase-push254` dirs gone vs TMPIMAGE208 census;
`phase-devsess36`, `phase-health195`, `phase-push255`, `phase-status161` dirs new at census snapshot vs TMPIMAGE208 census;
guard trio + ipa + muperfect unchanged;
ASSETS202 audit PRESENT at probe (26667 B, logs 4, scratch PRESENT) and at endprobe (26667 B, logs 4, scratch PRESENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T08:35:18+02:00 -> 2026-12-12T08:35:19+02:00: dir list 32 -> 32 excl. own (+0, listdir only, no sizes);
sibling snapshots probe vs endprobe identical (all stems identical).
Endprobe siblings: status161 audit ABSENT logs 1 scratch PRESENT; release179 audit ABSENT logs 0 scratch ABSENT; hangsynth147 audit ABSENT logs 0 scratch PRESENT; health195 audit ABSENT logs 15 scratch PRESENT; assets202 audit PRESENT 26667 logs 4 scratch PRESENT; devsess36 audit PRESENT 19731 logs 2 scratch PRESENT; push255 audit ABSENT logs 1 scratch PRESENT; tmpimage209 audit ABSENT logs 1 scratch PRESENT; tmpimage208 audit PRESENT 20858 logs 6 scratch ABSENT.
Disk watch: census-live DF_FREE_LIVE 7570571264 at probe
(census log). TMPIMAGE208 probe token 7572897792.
Arithmetic: 7570571264-7572897792=-2326528
Arithmetic: 7708535-7618858=89677
Arithmetic: 1366855559-1366765882=89677
Arithmetic: 1367178390-1367088713=89677
Arithmetic: 32-30=2
Arithmetic: 7-5=2
Arithmetic: 25-25=0
Arithmetic: 7618858+30166+54753+4758=7708535
Arithmetic: 33884-3718=30166
Arithmetic: 30166+54753+4758=89677
Arithmetic: 33884+11997+1668659+54753+117808+5816676+4758=7708535
Arithmetic: 33884+430722241+929689528+54753+117808+6232587+4758=1366855559
Arithmetic: 1366855559+322831=1367178390
Live free vs TMPIMAGE208 probe by -2326528 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7570571264 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 32
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7708535
- NONZERO_TOTAL_BYTES_DU 1366855559
- ALL_PHASE_DU_TOTAL 1367178390
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7570571264

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-208 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2, and briefed present devsess36/health195/push255 zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage209` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status161/release179/hangsynth147/health195/assets202/devsess36/push255 + own — status161/hangsynth147/health195/assets202/devsess36/push255 present, release179 no dir at snapshot);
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

## Delta vs TMPIMAGE208

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE208:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE208 census scan: `phase-health194`, `phase-push254`.
New at census snapshot scan: `phase-devsess36`, `phase-health195`, `phase-push255`, `phase-status161`.
Changed continuing: `phase-assets202` 3718 -> 33884 (+30166), `phase-hangsynth147` 0 -> 54753 (+54753); guard/ipa/muperfect delta 0.
Phase dirs excl. own 30 -> 32 (+2; +4 new (devsess36, health195, push255, status161) -2 gone (health194, push254) = +2; scan snapshot 32, endprobe 32).
Depth≤2 nonzero total 7618858 -> 7708535 (+89677; gone nonzero -0 (health194/push254 were zero),
new nonzero +4758 (status161 4758) plus changed continuing +84919 (assets202 +30166, hangsynth147 +54753),
gone zero -2 dirs (health194, push254),
new zero +3 dirs (devsess36, health195, push255),
hangsynth147 zero->nonzero -1 zero dir,
guard/ipa/muperfect delta 0,
net +89677).
Arithmetic: 7708535-7618858=89677
Arithmetic: 1366855559-1366765882=89677
Arithmetic: 1367178390-1367088713=89677
Arithmetic: 32-30=2
Arithmetic: 7-5=2
Arithmetic: 25-25=0
Arithmetic: 7618858+30166+54753+4758=7708535
DU nonzero total 1366765882 -> 1366855559 (+89677). All-phase du
total 1367088713 -> 1367178390 (+89677). Zero count 25 -> 25
(depth≤2; gone zero health194/push254, new zero devsess36/health195/push255, hangsynth147 zero->nonzero, gone nonzero none, new nonzero status161).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS202 audit PRESENT at probe and at endprobe, scratch PRESENT at both census snapshots; snapshot values above govern. TMPIMAGE208 audit PRESENT at probe (20858 B, logs 6, scratch ABSENT).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T08:35:18+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.320h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.388h) |
| tmp/phase-assets202 | 33884 | 33884 | 3 | 2026-12-12T08:34:10+02:00 | 2026-12-12T08:34:10+02:00 | ACTIVE briefed (<24h, 0.019h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.689h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.937h) |
| tmp/phase-devsess36 | 0 | 0 | 0 | 2026-12-12T08:34:12+02:00 | 2026-12-12T08:34:12+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.018h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.625h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.359h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 11.855h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.595h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.595h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.594h) |
| tmp/phase-hangsynth147 | 54753 | 54753 | 3 | 2026-12-12T08:34:58+02:00 | 2026-12-12T08:35:03+02:00 | ACTIVE briefed (<24h, 0.004h) |
| tmp/phase-health195 | 0 | 0 | 0 | 2026-12-12T08:34:55+02:00 | 2026-12-12T08:34:55+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.006h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.594h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.875h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.588h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.589h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.587h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 11.859h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.241h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.139h) |
| tmp/phase-push255 | 0 | 0 | 0 | 2026-12-12T08:35:08+02:00 | 2026-12-12T08:35:08+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.003h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.540h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.539h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.539h) |
| tmp/phase-status161 | 4758 | 4758 | 1 | 2026-12-12T08:34:13+02:00 | 2026-12-12T08:34:13+02:00 | ACTIVE briefed (<24h, 0.018h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.539h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.751h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.139h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.239h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.549h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release179 no dir at snapshot scan.
Endprobe churn: +0 32 -> 32 excl. own (listdir only); sibling snapshots probe vs endprobe identical.
ASSETS202 sibling audit PRESENT at probe and at endprobe (26667 B, logs 4, scratch PRESENT at both census snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 32 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
 6 of 7 briefed slots excl. own at snapshot scan; endprobe 32 excl. own).
Nonzero depth≤2 total 7708535 B; nonzero `du -sb` total
1366855559 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367178390 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (13.498h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.875h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(10.641h old); touch newest 2026-12-11T19:50:13+02:00 (12.751h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:35:18+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE208/TMPIMAGE207/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:35:18+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE208 tokens
(untouched vs TMPIMAGE208); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 11.855 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.359 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 11.859 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:35:18+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 11.855h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.359h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 11.859h remaining). Live depth≤2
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
status161/release179/hangsynth147/health195/assets202/devsess36/push255/tmpimage209 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
checkfix 20:39:06, winhostspec 21:20:57, drivers2 guard 21:56:52) —
re-census then. Prior TMPIMAGE208 hours 11.890/13.394/11.894 at its probe, TMPIMAGE207 hours 11.928/13.432/11.932 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage209.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 32, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7708535,
NONZERO_TOTAL_BYTES_DU 1366855559, ALL_PHASE_DU_TOTAL 1367178390,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 11.855/13.359/11.859,
prior 11.890/13.394/11.894,
prior 11.928/13.432/11.932,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status161
tmp/phase-release179 tmp/phase-hangsynth147
tmp/phase-health195 tmp/phase-assets202
tmp/phase-devsess36 tmp/phase-push255
tmp/phase-tmpimage209
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/phase-health194 tmp/phase-push254
tmp/stockxbl/xbl.elf,
delta arithmetic 7708535-7618858=89677,
1366855559-1366765882=89677, 1367178390-1367088713=89677,
32-30=2, 7-5=2, 25-25=0,
7570571264, 7572897792,
-2326528, 89677, 13.498, 12.875, 12.751, 10.641,
26667, 19731, 20858, 33884, 54753, 4758, 3718, 30166, 84919,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage209-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage209/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage209-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage209-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage209-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage209-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage209.py`,
`logs/phase-tmpimage209-*.log`.
