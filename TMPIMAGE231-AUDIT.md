# TMPIMAGE231 audit — `tmp/phase-*` census #231 (REPORT ONLY)
Lane TMPIMAGE231. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage231/` (census script, removed
at end, verified absent).
Logs: `logs/phase-tmpimage231-*.log`.
Harness: `scripts/test-tmpimage231.py`.
Sources read: `TMPIMAGE230-AUDIT.md` (32 dirs excl. own scan, 8 nonzero
  7693071 B depth≤2 / 1366840095 B du, 24 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 10.858h /
  drivers2 12.362h / pack10 10.862h remaining then at
  2026-12-12T09:35:09+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS219-AUDIT.md` sibling
  snapshot-or-absent (ABSENT at probe below, logs 0, scratch ABSENT).
Primary evidence: `logs/phase-tmpimage231-census.log` (probe
 2026-12-12T09:39:34+02:00, cutoff 2026-12-11T09:39:34+02:00;
 end listdir re-check in same log, names/mtimes only, no sizes;
 second endprobe `logs/phase-tmpimage231-endprobe.log`
 2026-12-12T09:39:50+02:00).
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status176 audit ABSENT logs 0 scratch PRESENT;
release196 audit ABSENT logs 0 scratch ABSENT;
hangsynth160 audit ABSENT logs 0 scratch ABSENT;
health210 audit ABSENT logs 0 scratch ABSENT;
assets219 audit ABSENT logs 0 scratch ABSENT;
devsess40 audit ABSENT logs 0 scratch PRESENT;
push271 audit ABSENT logs 0 scratch ABSENT;
tmpimage231 audit ABSENT logs 1 scratch PRESENT;
tmpimage230 audit PRESENT 21670 logs 7 scratch ABSENT.
ACTIVE_NAMES phase-status176 phase-release196 phase-hangsynth160 phase-health210 phase-assets219 phase-devsess40 phase-push271 phase-tmpimage231.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 2 of 7 briefed slots excl. own (phase-status176, phase-devsess40 present; phase-release196, phase-hangsynth160, phase-health210, phase-assets219, phase-push271 no dir at snapshot).
Own `phase-tmpimage231` excluded from counts.
Churn TMPIMAGE230 probe (2026-12-12T09:35:09+02:00) -> this probe scan (2026-12-12T09:39:34+02:00):
`phase-assets218`, `phase-hangsynth159`, `phase-push270`, `phase-release195`, `phase-shafix89`, `phase-status175` dirs gone vs TMPIMAGE230 census;
`phase-devsess40`, `phase-status176` dirs new at census snapshot scan vs TMPIMAGE230 census (next-generation/concurrent lanes);
guard trio + ipa + muperfect unchanged;
ASSETS219 audit ABSENT at probe (logs 0, scratch ABSENT); snapshot-or-absent, may churn after probe — snapshot only.
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T09:39:34+02:00 -> 2026-12-12T09:39:34+02:00: dir list 28 -> 28 excl. own (0, listdir only, no sizes; none added/removed in census log);
second endprobe 2026-12-12T09:39:50+02:00 shows 32 excl. own (phase-assets219, phase-hangsynth160, phase-health210, phase-push271 new vs scan; volatile churn after probe, snapshot above governs).
Endprobe siblings at census endprobe: dir list 32; sibling audits status176 ABSENT, release196 ABSENT, hangsynth160 ABSENT, health210 ABSENT, assets219 ABSENT, devsess40 ABSENT, push271 ABSENT, tmpimage230 21670 on recheck.
Disk watch: census-live DF_FREE_LIVE 7421775872 at probe
(census log). TMPIMAGE230 probe token 7431118848.
Arithmetic: 7421775872-7431118848=-9342976
Arithmetic: 7422365696-7421775872=589824
Arithmetic: 7421775872-7431008256=-9232384
Arithmetic: 7620626-7693071=-72445
Arithmetic: 1366767650-1366840095=-72445
Arithmetic: 1367090481-1367162926=-72445
Arithmetic: 28-32=-4
Arithmetic: 5-8=-3
Arithmetic: 23-24=-1
Arithmetic: 5486-77931=-72445
Arithmetic: 77931-5486=72445
Arithmetic: 7620626-7693071+77931=5486
Arithmetic: 26615+44746+405+6165=77931
Arithmetic: 11997+1668659+117808+5486+5816676=7620626
Arithmetic: 430722241+929689528+117808+5486+6232587=1366767650
Arithmetic: 1366767650+322831=1367090481
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE230 probe by -9342976 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7421775872 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7620626
- NONZERO_TOTAL_BYTES_DU 1366767650
- ALL_PHASE_DU_TOTAL 1367090481
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7421775872
- DF_FREE_END 7422365696

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-230 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2, `phase-devsess40` briefed zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage231` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status176/release196/hangsynth160/health210/assets219/devsess40/push271 + own — tmp/phase-status176 tmp/phase-release196 tmp/phase-hangsynth160 tmp/phase-health210 tmp/phase-assets219 tmp/phase-devsess40 tmp/phase-push271 tmp/phase-tmpimage231 — 2 of 7 briefed present at snapshot scan: status176, devsess40);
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

## Delta vs TMPIMAGE230

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE230:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE230 census scan: `phase-assets218`, `phase-hangsynth159`, `phase-push270`, `phase-release195`, `phase-shafix89`, `phase-status175`.
New at census snapshot scan: `phase-devsess40`, `phase-status176`.
Phase dirs excl. own 32 -> 28 (-4; +2 new (devsess40, status176) -6 gone (assets218, hangsynth159, push270, release195, shafix89, status175) = -4; scan snapshot 28, endprobe 28, second endprobe 32).
Depth≤2 nonzero total 7693071 -> 7620626 (-72445; new nonzero +5486 (status176 5486),
gone nonzero -77931 (assets218 26615 + hangsynth159 44746 + push270 405 + status175 6165),
gone zero -0 B dirs (release195, shafix89),
new zero +1 dir (devsess40),
guard/ipa/muperfect delta 0,
net -72445).
Arithmetic: 7620626-7693071=-72445
Arithmetic: 1366767650-1366840095=-72445
Arithmetic: 1367090481-1367162926=-72445
Arithmetic: 28-32=-4
Arithmetic: 5-8=-3
Arithmetic: 23-24=-1
DU nonzero total 1366840095 -> 1366767650 (-72445). All-phase du
total 1367162926 -> 1367090481 (-72445). Zero count 24 -> 23
(depth≤2; gone zero release195/shafix89, gone nonzero assets218/hangsynth159/push270/status175, new zero devsess40, new nonzero status176).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS219 audit ABSENT at probe, logs 0, scratch ABSENT at census snapshot; snapshot-or-absent recorded, sibling may churn after (second endprobe scratch PRESENT, audit ABSENT, logs 4 then). TMPIMAGE230 audit PRESENT at probe (21670 B, logs 7, scratch ABSENT). Status176 audit ABSENT, release196 ABSENT, hangsynth160 ABSENT, health210 ABSENT, devsess40 ABSENT, push271 ABSENT at probe. No endprobe-added dirs in census log (28 -> 28); second endprobe 32.
Briefed-ACTIVE absent dirs at scan: tmp/phase-release196, tmp/phase-hangsynth160, tmp/phase-health210, tmp/phase-assets219, tmp/phase-push271 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status176, tmp/phase-devsess40.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T09:39:34+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.391h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 2.459h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.761h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.008h) |
| tmp/phase-devsess40 | 0 | 0 | 0 | 2026-12-12T09:39:30+02:00 | 2026-12-12T09:39:30+02:00 | ZERO (ACTIVE briefed <24h, 0.001h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.697h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 12.288h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 10.784h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.666h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.666h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.665h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.665h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 13.947h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.659h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.661h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 10.659h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 10.788h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.312h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.210h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.611h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.611h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.611h) |
| tmp/phase-status176 | 5486 | 5486 | 1 | 2026-12-12T09:39:14+02:00 | 2026-12-12T09:39:14+02:00 | ACTIVE briefed nonzero depth≤2 (<24h, 0.006h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.610h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.823h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.210h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.311h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.620h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release196, tmp/phase-hangsynth160, tmp/phase-health210, tmp/phase-assets219, tmp/phase-push271 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status176, tmp/phase-devsess40.
Endprobe churn: 0 28 -> 28 excl. own (listdir only, none added/removed, no sizes); second endprobe 32 excl. own at 09:39:50 (assets219, hangsynth160, health210, push271 new, volatile).
ASSETS219 sibling audit ABSENT at probe (logs 0, scratch ABSENT at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
 2 of 7 briefed slots excl. own at snapshot scan; endprobe 28 excl. own, second endprobe 32).
Nonzero depth≤2 total 7620626 B; nonzero `du -sb` total
1366767650 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367090481 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (14.569h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (13.947h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(11.712h old); touch newest 2026-12-11T19:50:13+02:00 (13.823h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T09:39:34+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE230/TMPIMAGE229/TMPRECLAIM1, re-timed live
at probe 2026-12-12T09:39:34+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE230 tokens
(untouched vs TMPIMAGE230); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 10.784 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 12.288 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 10.788 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T09:39:34+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 10.784h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 12.288h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 10.788h remaining). Live depth≤2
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
status176/release196/hangsynth160/health210/assets219/devsess40/push271/tmpimage231 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE230 hours 10.858/12.362/10.862 at its probe, TMPIMAGE229 hours 10.895/12.399/10.899 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage231.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7620626,
NONZERO_TOTAL_BYTES_DU 1366767650, ALL_PHASE_DU_TOTAL 1367090481,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 10.784/12.288/10.788,
prior 10.858/12.362/10.862,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status176
tmp/phase-release196 tmp/phase-hangsynth160
tmp/phase-health210 tmp/phase-assets219
tmp/phase-devsess40 tmp/phase-push271
tmp/phase-tmpimage231
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-devsess40
tmp/stockxbl/xbl.elf,
delta arithmetic 7620626-7693071=-72445,
1366767650-1366840095=-72445, 1367090481-1367162926=-72445,
28-32=-4, 5-8=-3, 23-24=-1,
7421775872, 7431118848,
-9342976, -72445, 21670, 14.569, 13.947, 13.823, 11.712,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage231-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage231/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage231-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage231-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage231-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage231-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage231.py`,
`logs/phase-tmpimage231-*.log`.
