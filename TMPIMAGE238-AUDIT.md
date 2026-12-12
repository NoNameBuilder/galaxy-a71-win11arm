# TMPIMAGE238 audit — `tmp/phase-*` census #238 (REPORT ONLY)
Lane TMPIMAGE238. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage238/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage238-*.log`.
Harness: `scripts/test-tmpimage238.py`.
Sources read: `TMPIMAGE237-AUDIT.md` (31 dirs excl. own scan, 8 nonzero
  7679578 B depth≤2 / 1366826602 B du, 23 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 10.592h /
  drivers2 12.096h / pack10 10.596h remaining then at
  2026-12-12T09:51:06+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS226-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 33881 B at probe below, logs 4, scratch PRESENT).
Primary evidence: `logs/phase-tmpimage238-census.log` (probe
 2026-12-12T09:53:10+02:00, cutoff 2026-12-11T09:53:10+02:00;
 end listdir re-check in same log at 2026-12-12T09:53:10+02:00,
 names/mtimes only, no sizes).
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status180 audit ABSENT logs 1 scratch PRESENT;
release201 audit 30041 logs 6 scratch ABSENT;
hangsynth162 audit ABSENT logs 5 scratch ABSENT;
health217 audit ABSENT logs 16 scratch PRESENT;
assets226 audit 33881 logs 4 scratch PRESENT;
phoneready41 audit 11980 logs 7 scratch ABSENT;
push275 audit ABSENT logs 3 scratch PRESENT;
tmpimage238 audit ABSENT logs 1 scratch PRESENT;
tmpimage237 audit 21241 logs 7 scratch ABSENT.
ACTIVE_NAMES phase-status180 phase-release201 phase-hangsynth162 phase-health217 phase-assets226 phase-phoneready41 phase-push275 phase-tmpimage238.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 4 of 7 briefed slots excl. own (phase-status180, phase-health217, phase-assets226, phase-push275 present; phase-release201, phase-hangsynth162, phase-phoneready41 no dir at snapshot).
Own `phase-tmpimage238` excluded from counts.
Churn TMPIMAGE237 probe (2026-12-12T09:51:06+02:00) -> this probe scan (2026-12-12T09:53:10+02:00):
`phase-assets225`, `phase-hangsynth162`, `phase-health216`, `phase-status179` dirs gone vs TMPIMAGE237 census scan;
`phase-assets226`, `phase-hangsynth163`, `phase-health217`, `phase-status180` dirs new at census snapshot scan vs TMPIMAGE237 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS226 audit PRESENT 33881 at probe (logs 4, scratch PRESENT; was PRESENT at TMPIMAGE237 probe as ASSETS224 32205); snapshot-or-absent, may churn after probe — snapshot only.
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T09:53:10+02:00 -> 2026-12-12T09:53:10+02:00: dir list 31 -> 31 excl. own (listdir only, no sizes; no change in census log).
Endprobe siblings at census endprobe: dir list 31; sibling audits status180 ABSENT, release201 30041, hangsynth162 ABSENT, health217 21193, assets226 33881, phoneready41 11980, push275 ABSENT, tmpimage237 21241 on recheck.
Disk watch: census-live DF_FREE_LIVE 7381749760 at probe
(census log). TMPIMAGE237 probe token 7384014848.
Arithmetic: 7381749760-7384014848=-2265088
Arithmetic: 7381499904-7384014848=-2514944
Arithmetic: 7677338-7679578=-2240
Arithmetic: 1366824362-1366826602=-2240
Arithmetic: 1367147193-1367149433=-2240
Arithmetic: 31-31=0
Arithmetic: 8-8=0
Arithmetic: 23-23=0
Arithmetic: 31011+2995+9377+18099-63722=-2240
Arithmetic: 31011+2995=34006
Arithmetic: 34006+9377=43383
Arithmetic: 43383+18099=61482
Arithmetic: 61482-63722=-2240
Arithmetic: 11997+1668659+31011+2995+117808+5816676+18815+9377=7677338
Arithmetic: 430722241+929689528+31011+2995+117808+6232587+18815+9377=1366824362
Arithmetic: 1366824362+322831=1367147193
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE237 probe by -2265088 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7381749760 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 8
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7677338
- NONZERO_TOTAL_BYTES_DU 1366824362
- ALL_PHASE_DU_TOTAL 1367147193
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7381749760
- DF_FREE_END 7381499904

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-237 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage238` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status180/release201/hangsynth162/health217/assets226/phoneready41/push275 + own — tmp/phase-status180 tmp/phase-release201 tmp/phase-hangsynth162 tmp/phase-health217 tmp/phase-assets226 tmp/phase-phoneready41 tmp/phase-push275 tmp/phase-tmpimage238 — 4 of 7 briefed present at snapshot scan: status180, health217, assets226, push275);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-hangsynth163).

## Delta vs TMPIMAGE237

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE237:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE237 census scan: `phase-assets225`, `phase-hangsynth162`, `phase-health216`, `phase-status179`.
New at census snapshot scan: `phase-assets226`, `phase-hangsynth163`, `phase-health217`, `phase-status180`.
Phase dirs excl. own 31 -> 31 (+0; +4 new (assets226, hangsynth163, health217, status180) -4 gone (assets225, hangsynth162, health216, status179) = +0; scan snapshot 31, census end 31).
Depth≤2 nonzero total 7679578 -> 7677338 (-2240; new nonzero +31011 (assets226) +2995 (health217) +9377 (status180),
push275 growth +18099 (716 -> 18815),
gone nonzero -63722 (assets225 2897 + health216 1849 + hangsynth162 58976 = 63722),
gone zero -1 dir (status179),
new zero +1 dir (hangsynth163),
guard/ipa/muperfect delta 0,
net -2240).
Arithmetic: 7677338-7679578=-2240
Arithmetic: 1366824362-1366826602=-2240
Arithmetic: 1367147193-1367149433=-2240
Arithmetic: 31-31=0
Arithmetic: 8-8=0
Arithmetic: 23-23=0
DU nonzero total 1366826602 -> 1366824362 (-2240). All-phase du
total 1367149433 -> 1367147193 (-2240). Zero count 23 -> 23
(depth≤2; gone zero status179, new zero hangsynth163, new nonzero assets226/health217/status180, gone nonzero assets225/health216/hangsynth162, push275 nonzero->nonzero growth).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS226 audit PRESENT 33881 at probe, logs 4, scratch PRESENT at census snapshot; snapshot-or-absent recorded, sibling may churn after (endprobe logs 4, scratch PRESENT). TMPIMAGE237 audit PRESENT at probe (21241 B, logs 7, scratch ABSENT). Phoneready41 audit PRESENT 11980, assets226 PRESENT 33881 at probe; hangsynth162 ABSENT at probe; status180 ABSENT, release201 PRESENT 30041, health217 ABSENT at probe (21193 at endprobe), push275 ABSENT at probe. No endprobe-added dirs in scan snapshot (31); census end 31.
Briefed-ACTIVE absent dirs at scan: tmp/phase-release201, tmp/phase-hangsynth162, tmp/phase-phoneready41 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status180, tmp/phase-health217, tmp/phase-assets226, tmp/phase-push275.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T09:53:10+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.617h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 2.686h) |
| tmp/phase-assets226 | 31011 | 31011 | 2 | 2026-12-12T09:53:02+02:00 | 2026-12-12T09:53:07+02:00 | ACTIVE briefed nonzero (<24h, 0.001h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.987h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.234h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.923h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 12.062h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 10.558h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.893h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.892h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.891h) |
| tmp/phase-hangsynth163 | 0 | 0 | 0 | 2026-12-12T09:53:07+02:00 | 2026-12-12T09:53:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.001h) |
| tmp/phase-health217 | 2995 | 2995 | 1 | 2026-12-12T09:52:27+02:00 | 2026-12-12T09:52:27+02:00 | ACTIVE briefed nonzero (<24h, 0.012h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.891h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 14.173h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.886h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.887h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 10.885h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 10.561h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.539h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.436h) |
| tmp/phase-push275 | 18815 | 18815 | 8 | 2026-12-12T09:53:09+02:00 | 2026-12-12T09:53:09+02:00 | ACTIVE briefed nonzero (<24h, 0.000h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.837h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.837h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.837h) |
| tmp/phase-status180 | 9377 | 9377 | 2 | 2026-12-12T09:53:09+02:00 | 2026-12-12T09:53:09+02:00 | ACTIVE briefed nonzero (<24h, 0.000h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.836h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.049h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.437h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.537h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.846h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release201, tmp/phase-hangsynth162, tmp/phase-phoneready41 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status180, tmp/phase-health217, tmp/phase-assets226, tmp/phase-push275.
Endprobe churn: scan 31 -> census end 31 (no change at 09:53:10).
ASSETS226 sibling audit PRESENT 33881 at probe (logs 4, scratch PRESENT at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
 4 of 7 briefed slots excl. own at snapshot scan; census end 31 excl. own).
Nonzero depth≤2 total 7677338 B; nonzero `du -sb` total
1366824362 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367147193 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (14.796h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (14.173h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(11.938h old); touch newest 2026-12-11T19:50:13+02:00 (14.049h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T09:53:10+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE237/TMPIMAGE236/TMPRECLAIM1, re-timed live
at probe 2026-12-12T09:53:10+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE237 tokens
(untouched vs TMPIMAGE237); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 10.558 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 12.062 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 10.561 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T09:53:10+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 10.558h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 12.062h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 10.561h remaining). Live depth≤2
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
status180/release201/hangsynth162/health217/assets226/phoneready41/push275/tmpimage238 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE237 hours 10.592/12.096/10.596 at its probe, TMPIMAGE236 hours 10.619/12.123/10.623 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage238.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7677338,
NONZERO_TOTAL_BYTES_DU 1366824362, ALL_PHASE_DU_TOTAL 1367147193,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 10.558/12.062/10.561,
prior 10.592/12.096/10.596,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status180
tmp/phase-release201 tmp/phase-hangsynth162
tmp/phase-health217 tmp/phase-assets226
tmp/phase-phoneready41 tmp/phase-push275
tmp/phase-tmpimage238
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets226
tmp/phase-health217 tmp/phase-status180
tmp/phase-hangsynth163 tmp/phase-push275
tmp/stockxbl/xbl.elf,
delta arithmetic 7677338-7679578=-2240,
1366824362-1366826602=-2240, 1367147193-1367149433=-2240,
31-31=0, 8-8=0, 23-23=0,
7381749760, 7384014848, 7381499904,
-2265088, -2514944, -2240, 21241, 33881, 30041, 21193, 11980, 31011, 2995, 9377, 18815, 18099, 43383, 63722, 14.796, 14.173, 14.049, 11.938,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage238-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage238/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage238-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage238-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage238-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage238-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage238.py`,
`logs/phase-tmpimage238-*.log`.
