# TMPIMAGE232 audit — `tmp/phase-*` census #232 (REPORT ONLY)
Lane TMPIMAGE232. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage232/` (census script, removed
at end, verified absent).
Logs: `logs/phase-tmpimage232-*.log`.
Harness: `scripts/test-tmpimage232.py`.
Sources read: `TMPIMAGE231-AUDIT.md` (28 dirs excl. own scan, 5 nonzero
  7620626 B depth≤2 / 1366767650 B du, 23 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 10.784h /
  drivers2 12.288h / pack10 10.788h remaining then at
  2026-12-12T09:39:34+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS219-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 30564 B at probe below, logs 8, scratch ABSENT).
Primary evidence: `logs/phase-tmpimage232-census.log` (probe
 2026-12-12T09:42:42+02:00, cutoff 2026-12-11T09:42:42+02:00;
 end listdir re-check in same log, names/mtimes only, no sizes;
 second endprobe `logs/phase-tmpimage232-endprobe.log`
 2026-12-12T09:42:54+02:00).
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status177 audit ABSENT logs 0 scratch PRESENT;
release196 audit PRESENT 29762 logs 0 scratch ABSENT;
hangsynth160 audit ABSENT logs 0 scratch PRESENT;
health210 audit PRESENT 21281 logs 19 scratch ABSENT;
assets219 audit PRESENT 30564 logs 8 scratch ABSENT;
devsess40 audit PRESENT 19975 logs 6 scratch ABSENT;
push271 audit ABSENT logs 2 scratch PRESENT;
tmpimage232 audit ABSENT logs 1 scratch PRESENT;
tmpimage231 audit PRESENT 21016 logs 7 scratch ABSENT;
status176 audit PRESENT 49823 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status177 phase-release196 phase-hangsynth160 phase-health210 phase-assets219 phase-devsess40 phase-push271 phase-tmpimage232.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 2 of 7 briefed slots excl. own (phase-hangsynth160, phase-push271 present; phase-status177, phase-release196, phase-health210, phase-assets219, phase-devsess40 no dir at snapshot).
Own `phase-tmpimage232` excluded from counts.
Churn TMPIMAGE231 probe (2026-12-12T09:39:34+02:00) -> this probe scan (2026-12-12T09:42:42+02:00):
`phase-devsess40`, `phase-status176` dirs gone vs TMPIMAGE231 census;
`phase-hangsynth160`, `phase-push271` dirs new at census snapshot scan vs TMPIMAGE231 census (were second-endprobe additions there);
guard trio + ipa + muperfect unchanged;
ASSETS219 audit PRESENT 30564 at probe (logs 8, scratch ABSENT; was ABSENT at TMPIMAGE231 probe); snapshot-or-absent, may churn after probe — snapshot only.
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T09:42:42+02:00 -> 2026-12-12T09:42:42+02:00: dir list 28 -> 29 excl. own (listdir only, no sizes; +1 status177 in census log);
second endprobe 2026-12-12T09:42:54+02:00 shows 30 excl. own (phase-health211, phase-status177 new vs scan; hangsynth160 dir mtime updated 09:42:54; volatile churn after probe, snapshot above governs).
Endprobe siblings at census endprobe: dir list 30; sibling audits status177 ABSENT, release196 29762, hangsynth160 ABSENT, health210 21281, assets219 30564, devsess40 19975, push271 ABSENT, tmpimage231 21016 on recheck.
Disk watch: census-live DF_FREE_LIVE 7413473280 at probe
(census log). TMPIMAGE231 probe token 7421775872.
Arithmetic: 7413473280-7421775872=-8302592
Arithmetic: 7412838400-7413473280=-634880
Arithmetic: 7413473280-7422365696=-8892416
Arithmetic: 7615140-7620626=-5486
Arithmetic: 1366762164-1366767650=-5486
Arithmetic: 1367084995-1367090481=-5486
Arithmetic: 28-28=0
Arithmetic: 4-5=-1
Arithmetic: 24-23=1
Arithmetic: 5486-5486=0
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE231 probe by -8302592 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7413473280 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7615140
- NONZERO_TOTAL_BYTES_DU 1366762164
- ALL_PHASE_DU_TOTAL 1367084995
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7413473280
- DF_FREE_END 7412838400

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-231 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage232` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status177/release196/hangsynth160/health210/assets219/devsess40/push271 + own — tmp/phase-status177 tmp/phase-release196 tmp/phase-hangsynth160 tmp/phase-health210 tmp/phase-assets219 tmp/phase-devsess40 tmp/phase-push271 tmp/phase-tmpimage232 — 2 of 7 briefed present at snapshot scan: hangsynth160, push271);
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

## Delta vs TMPIMAGE231

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE231:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE231 census scan: `phase-devsess40`, `phase-status176`.
New at census snapshot scan: `phase-hangsynth160`, `phase-push271`.
Phase dirs excl. own 28 -> 28 (0; +2 new (hangsynth160, push271) -2 gone (devsess40, status176) = 0; scan snapshot 28, census end 29, second endprobe 30).
Depth≤2 nonzero total 7620626 -> 7615140 (-5486; new nonzero +0 (hangsynth160 0, push271 0),
gone nonzero -5486 (status176 5486),
gone zero -1 dir (devsess40),
new zero +2 dirs (hangsynth160, push271),
guard/ipa/muperfect delta 0,
net -5486).
Arithmetic: 7615140-7620626=-5486
Arithmetic: 1366762164-1366767650=-5486
Arithmetic: 1367084995-1367090481=-5486
Arithmetic: 28-28=0
Arithmetic: 4-5=-1
Arithmetic: 24-23=1
DU nonzero total 1366767650 -> 1366762164 (-5486). All-phase du
total 1367090481 -> 1367084995 (-5486). Zero count 23 -> 24
(depth≤2; gone zero devsess40, gone nonzero status176, new zero hangsynth160/push271).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS219 audit PRESENT 30564 at probe, logs 8, scratch ABSENT at census snapshot; snapshot-or-absent recorded, sibling may churn after (endprobe logs 10 then). TMPIMAGE231 audit PRESENT at probe (21016 B, logs 7, scratch ABSENT). Status177 audit ABSENT, hangsynth160 ABSENT, push271 ABSENT at probe; release196 PRESENT 29762, health210 PRESENT 21281, devsess40 PRESENT 19975 at probe. No endprobe-added dirs in scan snapshot (28); census end 29, second endprobe 30.
Briefed-ACTIVE absent dirs at scan: tmp/phase-status177, tmp/phase-release196, tmp/phase-health210, tmp/phase-assets219, tmp/phase-devsess40 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-hangsynth160, tmp/phase-push271.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T09:42:42+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.443h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 2.511h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.812h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.060h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.749h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 12.236h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 10.732h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.718h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.718h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.717h) |
| tmp/phase-hangsynth160 | 0 | 0 | 0 | 2026-12-12T09:39:40+02:00 | 2026-12-12T09:39:40+02:00 | ZERO (ACTIVE briefed <24h, 0.051h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.717h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 13.999h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.711h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.713h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 10.711h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 10.736h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.364h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.262h) |
| tmp/phase-push271 | 0 | 0 | 0 | 2026-12-12T09:39:37+02:00 | 2026-12-12T09:39:37+02:00 | ZERO (ACTIVE briefed <24h, 0.051h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.663h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.663h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.662h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.662h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.875h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.262h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.363h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.672h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status177, tmp/phase-release196, tmp/phase-health210, tmp/phase-assets219, tmp/phase-devsess40 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-hangsynth160, tmp/phase-push271.
Endprobe churn: scan 28 -> census end 29 (+status177), second endprobe 30 excl. own at 09:42:54 (health211, status177 new vs scan, volatile).
ASSETS219 sibling audit PRESENT 30564 at probe (logs 8, scratch ABSENT at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 2 of 7 briefed slots excl. own at snapshot scan; census end 29 excl. own, second endprobe 30).
Nonzero depth≤2 total 7615140 B; nonzero `du -sb` total
1366762164 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367084995 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (14.621h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (13.999h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(11.764h old); touch newest 2026-12-11T19:50:13+02:00 (13.875h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T09:42:42+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE231/TMPIMAGE230/TMPRECLAIM1, re-timed live
at probe 2026-12-12T09:42:42+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE231 tokens
(untouched vs TMPIMAGE231); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 10.732 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 12.236 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 10.736 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T09:42:42+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 10.732h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 12.236h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 10.736h remaining). Live depth≤2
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
status177/release196/hangsynth160/health210/assets219/devsess40/push271/tmpimage232 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE231 hours 10.784/12.288/10.788 at its probe, TMPIMAGE230 hours 10.858/12.362/10.862 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage232.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7615140,
NONZERO_TOTAL_BYTES_DU 1366762164, ALL_PHASE_DU_TOTAL 1367084995,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 10.732/12.236/10.736,
prior 10.784/12.288/10.788,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status177
tmp/phase-release196 tmp/phase-hangsynth160
tmp/phase-health210 tmp/phase-assets219
tmp/phase-devsess40 tmp/phase-push271
tmp/phase-tmpimage232
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-hangsynth160
tmp/stockxbl/xbl.elf,
delta arithmetic 7615140-7620626=-5486,
1366762164-1366767650=-5486, 1367084995-1367090481=-5486,
28-28=0, 4-5=-1, 24-23=1,
7413473280, 7421775872,
-8302592, -5486, 21016, 14.621, 13.999, 13.875, 11.764,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage232-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage232/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage232-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage232-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage232-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage232-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage232.py`,
`logs/phase-tmpimage232-*.log`.
