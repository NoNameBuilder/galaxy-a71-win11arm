# TMPIMAGE239 audit — `tmp/phase-*` census #239 (REPORT ONLY)
Lane TMPIMAGE239. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage239/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage239-*.log`.
Harness: `scripts/test-tmpimage239.py`.
Sources read: `TMPIMAGE238-AUDIT.md` (31 dirs excl. own scan, 8 nonzero
  7677338 B depth≤2 / 1366824362 B du, 23 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 10.558h /
  drivers2 12.062h / pack10 10.561h remaining then at
  2026-12-12T09:53:10+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS227-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 32589 B at probe below, logs 10, scratch ABSENT).
Primary evidence: `logs/phase-tmpimage239-census.log` (probe
 2026-12-12T09:55:22+02:00, cutoff 2026-12-11T09:55:22+02:00;
 end listdir re-check in same log, names/mtimes only, no sizes).
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status180 audit 55560 logs 3 scratch PRESENT;
release202 audit ABSENT logs 1 scratch PRESENT;
hangsynth163 audit ABSENT logs 2 scratch ABSENT;
health218 audit ABSENT logs 16 scratch PRESENT;
assets227 audit 32589 logs 10 scratch ABSENT;
stockready44 audit 9243 logs 6 scratch ABSENT;
push275 audit 4433 logs 7 scratch ABSENT;
tmpimage239 audit ABSENT logs 1 scratch PRESENT;
tmpimage238 audit 21433 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status180 phase-release202 phase-hangsynth163 phase-health218 phase-assets227 phase-stockready44 phase-push275 phase-tmpimage239.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 3 of 7 briefed slots excl. own (phase-status180, phase-health218, phase-release202 present; phase-hangsynth163, phase-assets227, phase-stockready44, phase-push275 no dir at snapshot).
Own `phase-tmpimage239` excluded from counts.
Churn TMPIMAGE238 probe (2026-12-12T09:53:10+02:00) -> this probe scan (2026-12-12T09:55:22+02:00):
`phase-assets226`, `phase-hangsynth163`, `phase-health217`, `phase-push275` dirs gone vs TMPIMAGE238 census scan;
`phase-health218`, `phase-release202` dirs new at census snapshot scan vs TMPIMAGE238 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS227 audit PRESENT 32589 at probe (logs 10, scratch ABSENT; was ABSENT minutes before probe, churned to PRESENT — snapshot only, may churn after probe).
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 29 -> 29 excl. own (listdir only, no sizes; no change in census log).
Endprobe siblings at census endprobe: dir list 29; sibling audits status180 55560, release202 ABSENT, hangsynth163 ABSENT, health218 ABSENT, assets227 32589, stockready44 9243, push275 4433, tmpimage238 21433 on recheck.
Disk watch: census-live DF_FREE_LIVE 7374921728 at probe
(census log). TMPIMAGE238 probe token 7381749760.
Arithmetic: 7374921728-7381749760=-6828032
Arithmetic: 7374872576-7381749760=-6877184
Arithmetic: 7654388-7677338=-22950
Arithmetic: 1366801412-1366824362=-22950
Arithmetic: 1367124243-1367147193=-22950
Arithmetic: 29-31=-2
Arithmetic: 6-8=-2
Arithmetic: 23-23=0
Arithmetic: 31011+2995+18815=52821
Arithmetic: 31011+2995=34006
Arithmetic: 34006+18815=52821
Arithmetic: 29871-52821=-22950
Arithmetic: 11997+1668659+29871+117808+5816676+9377=7654388
Arithmetic: 430722241+929689528+29871+117808+6232587+9377=1366801412
Arithmetic: 1366801412+322831=1367124243
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 29871+11997=41868
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE238 probe by -6828032 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7374921728 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7654388
- NONZERO_TOTAL_BYTES_DU 1366801412
- ALL_PHASE_DU_TOTAL 1367124243
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7374921728
- DF_FREE_END 7374872576

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-238 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage239` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status180/release202/hangsynth163/health218/assets227/stockready44/push275 + own — tmp/phase-status180 tmp/phase-release202 tmp/phase-hangsynth163 tmp/phase-health218 tmp/phase-assets227 tmp/phase-stockready44 tmp/phase-push275 tmp/phase-tmpimage239 — 3 of 7 briefed present at snapshot scan: status180, health218, release202);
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

## Delta vs TMPIMAGE238

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE238:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE238 census scan: `phase-assets226`, `phase-hangsynth163`, `phase-health217`, `phase-push275`.
New at census snapshot scan: `phase-health218`, `phase-release202`.
Phase dirs excl. own 31 -> 29 (-2; +2 new (health218, release202) -4 gone (assets226, hangsynth163, health217, push275) = -2; scan snapshot 29, census end 29).
Depth≤2 nonzero total 7677338 -> 7654388 (-22950; new nonzero +29871 (health218),
gone nonzero -52821 (assets226 31011 + health217 2995 + push275 18815 = 52821),
gone zero -1 dir (hangsynth163),
new zero +1 dir (release202),
guard/ipa/muperfect/status180 delta 0,
net -22950).
Arithmetic: 7654388-7677338=-22950
Arithmetic: 1366801412-1366824362=-22950
Arithmetic: 1367124243-1367147193=-22950
Arithmetic: 29-31=-2
Arithmetic: 6-8=-2
Arithmetic: 23-23=0
DU nonzero total 1366824362 -> 1366801412 (-22950). All-phase du
total 1367147193 -> 1367124243 (-22950). Zero count 23 -> 23
(depth≤2; gone zero hangsynth163, new zero release202, new nonzero health218, gone nonzero assets226/health217/push275).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS227 audit PRESENT 32589 at probe, logs 10, scratch ABSENT at census snapshot; snapshot-or-absent recorded, sibling may churn after (endprobe logs 10, scratch ABSENT). TMPIMAGE238 audit PRESENT at probe (21433 B, logs 6, scratch ABSENT). Stockready44 audit PRESENT 9243, push275 PRESENT 4433, status180 PRESENT 55560 at probe; assets227 PRESENT 32589 at probe; release201 superseded by release202 ABSENT at probe; hangsynth163 ABSENT at probe; health218 ABSENT at probe. No endprobe-added dirs in scan snapshot (29); census end 29.
Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth163, tmp/phase-assets227, tmp/phase-stockready44, tmp/phase-push275 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status180, tmp/phase-health218, tmp/phase-release202.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T09:55:22+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.654h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 2.723h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.024h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.271h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.960h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 12.025h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 10.521h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.930h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.929h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.928h) |
| tmp/phase-health218 | 29871 | 29871 | 18 | 2026-12-12T09:54:49+02:00 | 2026-12-12T09:54:49+02:00 | ACTIVE briefed nonzero (<24h, 0.009h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.928h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 14.210h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.922h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.924h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 10.922h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 10.525h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.575h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.473h) |
| tmp/phase-release202 | 0 | 0 | 0 | 2026-12-12T09:55:12+02:00 | 2026-12-12T09:55:12+02:00 | ACTIVE briefed ZERO (<24h, 0.003h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.874h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.874h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.874h) |
| tmp/phase-status180 | 9377 | 9377 | 2 | 2026-12-12T09:53:09+02:00 | 2026-12-12T09:53:09+02:00 | ACTIVE briefed nonzero (<24h, 0.037h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.873h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.086h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.473h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.574h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.883h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth163, tmp/phase-assets227, tmp/phase-stockready44, tmp/phase-push275 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status180, tmp/phase-health218, tmp/phase-release202.
Endprobe churn: scan 29 -> census end 29 (no change at probe).
ASSETS227 sibling audit PRESENT 32589 at probe (logs 10, scratch ABSENT at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
 3 of 7 briefed slots excl. own at snapshot scan; census end 29 excl. own).
Nonzero depth≤2 total 7654388 B; nonzero `du -sb` total
1366801412 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367124243 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (14.832h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (14.210h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(11.975h old); touch newest 2026-12-11T19:50:13+02:00 (14.086h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T09:55:22+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE238/TMPIMAGE237/TMPRECLAIM1, re-timed live
at probe 2026-12-12T09:55:22+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE238 tokens
(untouched vs TMPIMAGE238); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 10.521 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 12.025 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 10.525 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T09:55:22+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 10.521h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 12.025h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 10.525h remaining). Live depth≤2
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
status180/release202/hangsynth163/health218/assets227/stockready44/push275/tmpimage239 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE238 hours 10.558/12.062/10.561 at its probe, TMPIMAGE237 hours 10.592/12.096/10.596 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage239.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7654388,
NONZERO_TOTAL_BYTES_DU 1366801412, ALL_PHASE_DU_TOTAL 1367124243,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 10.521/12.025/10.525,
prior 10.558/12.062/10.561,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status180
tmp/phase-release202 tmp/phase-hangsynth163
tmp/phase-health218 tmp/phase-assets227
tmp/phase-stockready44 tmp/phase-push275
tmp/phase-tmpimage239
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets227
tmp/phase-health218 tmp/phase-status180
tmp/phase-release202 tmp/phase-push275
tmp/stockxbl/xbl.elf,
delta arithmetic 7654388-7677338=-22950,
1366801412-1366824362=-22950, 1367124243-1367147193=-22950,
29-31=-2, 6-8=-2, 23-23=0,
7374921728, 7381749760, 7374872576,
-6828032, -6877184, -22950, 21433, 32589, 9243, 4433, 55560, 29871, 52821, 34006, 41868, 31011, 2995, 18815, 9377, 14.832, 14.210, 14.086, 11.975,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage239-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage239/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage239-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage239-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage239-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage239-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage239.py`,
`logs/phase-tmpimage239-*.log`.
