# TMPIMAGE230 audit — `tmp/phase-*` census #230 (REPORT ONLY)
Lane TMPIMAGE230. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage230/` (census script, removed
at end, verified absent).
Logs: `logs/phase-tmpimage230-*.log`.
Harness: `scripts/test-tmpimage230.py`.
Sources read: `TMPIMAGE229-AUDIT.md` (30 dirs excl. own scan, 6 nonzero
  7622866 B depth≤2 / 1366769890 B du, 24 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 10.895h /
  drivers2 12.399h / pack10 10.899h remaining then at
  2026-12-12T09:32:54+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS218-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 29706 B at probe below, logs 3, scratch PRESENT).
Primary evidence: `logs/phase-tmpimage230-census.log` (probe
 2026-12-12T09:35:09+02:00, cutoff 2026-12-11T09:35:09+02:00;
 end listdir re-check in same log 2026-12-12T09:35:09+02:00,
 names/mtimes only, no sizes; second endprobe
 `logs/phase-tmpimage230-endprobe.log` 2026-12-12T09:35:53+02:00).
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status175 audit PRESENT 47323 logs 2 scratch PRESENT;
release195 audit PRESENT 30265 logs 1 scratch PRESENT;
hangsynth159 audit ABSENT logs 1 scratch PRESENT;
shafix89 audit ABSENT logs 2 scratch PRESENT;
assets218 audit PRESENT 29706 logs 3 scratch PRESENT;
pitgate37 audit PRESENT 9165 logs 6 scratch ABSENT;
push270 audit ABSENT logs 0 scratch PRESENT;
tmpimage230 audit ABSENT logs 1 scratch PRESENT;
tmpimage229 audit PRESENT 20958 logs 7 scratch ABSENT.
ACTIVE_NAMES phase-status175 phase-release195 phase-hangsynth159 phase-shafix89 phase-assets218 phase-pitgate37 phase-push270 phase-tmpimage230.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 6 of 7 briefed slots excl. own (phase-status175, phase-release195, phase-hangsynth159, phase-shafix89, phase-assets218, phase-push270 present; phase-pitgate37 no dir at snapshot).
Own `phase-tmpimage230` excluded from counts.
Churn TMPIMAGE229 probe (2026-12-12T09:32:54+02:00) -> this probe scan (2026-12-12T09:35:09+02:00):
`phase-health209`, `phase-push269`, `phase-status174` dirs gone vs TMPIMAGE229 census;
`phase-assets218`, `phase-hangsynth159`, `phase-push270`, `phase-shafix89`, `phase-status175` dirs new at census snapshot scan vs TMPIMAGE229 census (next-generation/concurrent lanes);
guard trio + ipa + muperfect unchanged;
ASSETS218 audit PRESENT 29706 at probe (logs 3, scratch PRESENT); snapshot-or-absent, may churn after probe — snapshot only.
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T09:35:09+02:00 -> 2026-12-12T09:35:09+02:00: dir list 32 -> 32 excl. own (0, listdir only, no sizes; none added/removed);
second endprobe 2026-12-12T09:35:53+02:00 shows 28 excl. own (phase-assets218, phase-hangsynth159, phase-release195, phase-status175 gone; volatile churn after probe, snapshot above governs).
Endprobe siblings at census endprobe: dir list identical 32; sibling audits status175 47323, release195 30265, hangsynth159 ABSENT, shafix89 ABSENT, assets218 29706, pitgate37 9165, push270 ABSENT, tmpimage229 20958 on recheck.
Disk watch: census-live DF_FREE_LIVE 7431118848 at probe
(census log). TMPIMAGE229 probe token 7432847360.
Arithmetic: 7431118848-7432847360=-1728512
Arithmetic: 7431008256-7431118848=-110592
Arithmetic: 7431118848-7432630272=-1511424
Arithmetic: 7693071-7622866=70205
Arithmetic: 1366840095-1366769890=70205
Arithmetic: 1367162926-1367092721=70205
Arithmetic: 32-30=2
Arithmetic: 8-6=2
Arithmetic: 24-24=0
Arithmetic: 0-70205=-70205
Arithmetic: 70205-70205=0
Arithmetic: 7622866-7726+77931=7693071
Arithmetic: 77931-7726=70205
Arithmetic: 26615+44746+405+6165=77931
Arithmetic: 7454+272=7726
Arithmetic: 11997+1668659+117808+26615+44746+405+6165+5816676=7693071
Arithmetic: 430722241+929689528+117808+26615+44746+405+6165+6232587=1366840095
Arithmetic: 1366840095+322831=1367162926
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE229 probe by -1728512 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7431118848 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 32
- NONZERO_PHASE_DIRS_LIVE 8
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7693071
- NONZERO_TOTAL_BYTES_DU 1366840095
- ALL_PHASE_DU_TOTAL 1367162926
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7431118848
- DF_FREE_END 7431008256

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-229 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2, `phase-release195` briefed zero, `phase-shafix89` briefed zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage230` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status175/release195/hangsynth159/shafix89/assets218/pitgate37/push270 + own — tmp/phase-status175 tmp/phase-release195 tmp/phase-hangsynth159 tmp/phase-shafix89 tmp/phase-assets218 tmp/phase-pitgate37 tmp/phase-push270 tmp/phase-tmpimage230 — 6 of 7 briefed present at snapshot scan: status175, release195, hangsynth159, shafix89, assets218, push270);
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

## Delta vs TMPIMAGE229

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE229:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE229 census scan: `phase-health209`, `phase-push269`, `phase-status174`.
New at census snapshot scan: `phase-assets218`, `phase-hangsynth159`, `phase-push270`, `phase-shafix89`, `phase-status175`.
Phase dirs excl. own 30 -> 32 (2; +5 new (assets218, hangsynth159, push270, shafix89, status175) -3 gone (health209, push269, status174) = 2; scan snapshot 32, endprobe 32, second endprobe 28).
Depth≤2 nonzero total 7622866 -> 7693071 (+70205; new nonzero +77931 (assets218 26615 + hangsynth159 44746 + push270 405 + status175 6165),
gone nonzero -7726 (status174 7454 + push269 272),
gone zero -0 B dirs (health209),
new zero +1 dir (shafix89),
guard/ipa/muperfect delta 0,
net +70205).
Arithmetic: 7693071-7622866=70205
Arithmetic: 1366840095-1366769890=70205
Arithmetic: 1367162926-1367092721=70205
Arithmetic: 32-30=2
Arithmetic: 8-6=2
Arithmetic: 24-24=0
DU nonzero total 1366769890 -> 1366840095 (+70205). All-phase du
total 1367092721 -> 1367162926 (+70205). Zero count 24 -> 24
(depth≤2; gone zero health209, gone nonzero status174/push269, new zero shafix89, new nonzero assets218/hangsynth159/push270/status175).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS218 audit PRESENT 29706 at probe, logs 3, scratch PRESENT at census snapshot; snapshot-or-absent recorded, sibling may churn after (second endprobe scratch ABSENT, audit 29706, logs 6 then). TMPIMAGE229 audit PRESENT at probe (20958 B, logs 7, scratch ABSENT). Status175 audit PRESENT 47323, release195 PRESENT 30265, hangsynth159 ABSENT, shafix89 ABSENT, pitgate37 PRESENT 9165, push270 ABSENT at probe. No endprobe-added dirs in census log (32 -> 32); second endprobe 28.
Pitgate37 briefed ACTIVE but no `tmp/phase-pitgate37` dir at snapshot.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T09:35:09+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.317h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 2.386h) |
| tmp/phase-assets218 | 26615 | 26615 | 2 | 2026-12-12T09:34:12+02:00 | 2026-12-12T09:34:12+02:00 | ACTIVE briefed nonzero depth≤2 (<24h, 0.016h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.687h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.934h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.623h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 12.362h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 10.858h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.593h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.592h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.591h) |
| tmp/phase-hangsynth159 | 44746 | 44746 | 1 | 2026-12-12T09:34:34+02:00 | 2026-12-12T09:34:34+02:00 | ACTIVE briefed nonzero depth≤2 (<24h, 0.010h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.591h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 13.873h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.585h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.587h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 10.585h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 10.862h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.238h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.136h) |
| tmp/phase-push270 | 405 | 405 | 1 | 2026-12-12T09:34:09+02:00 | 2026-12-12T09:34:09+02:00 | ACTIVE briefed nonzero depth≤2 (<24h, 0.017h) |
| tmp/phase-release195 | 0 | 0 | 0 | 2026-12-12T09:27:17+02:00 | 2026-12-12T09:27:17+02:00 | ZERO (ACTIVE briefed <24h, 0.131h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.537h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.537h) |
| tmp/phase-shafix89 | 0 | 0 | 0 | 2026-12-12T09:34:06+02:00 | 2026-12-12T09:34:06+02:00 | ZERO (ACTIVE briefed <24h, 0.017h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.537h) |
| tmp/phase-status175 | 6165 | 6165 | 1 | 2026-12-12T09:33:53+02:00 | 2026-12-12T09:33:53+02:00 | ACTIVE briefed nonzero depth≤2 (<24h, 0.021h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.536h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.749h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.136h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.237h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.546h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-pitgate37 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status175, tmp/phase-release195, tmp/phase-hangsynth159, tmp/phase-shafix89, tmp/phase-assets218, tmp/phase-push270.
Endprobe churn: 0 32 -> 32 excl. own (listdir only, none added/removed, no sizes); second endprobe 28 excl. own at 09:35:53 (assets218, hangsynth159, release195, status175 gone, volatile).
ASSETS218 sibling audit PRESENT 29706 at probe (logs 3, scratch PRESENT at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 32 (NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 6 of 7 briefed slots excl. own at snapshot scan; endprobe 32 excl. own, second endprobe 28).
Nonzero depth≤2 total 7693071 B; nonzero `du -sb` total
1366840095 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367162926 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (14.495h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (13.873h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(11.638h old); touch newest 2026-12-11T19:50:13+02:00 (13.749h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T09:35:09+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE229/TMPIMAGE228/TMPRECLAIM1, re-timed live
at probe 2026-12-12T09:35:09+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE229 tokens
(untouched vs TMPIMAGE229); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 10.858 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 12.362 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 10.862 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T09:35:09+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 10.858h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 12.362h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 10.862h remaining). Live depth≤2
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
status175/release195/hangsynth159/shafix89/assets218/pitgate37/push270/tmpimage230 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE229 hours 10.895/12.399/10.899 at its probe, TMPIMAGE228 hours 10.991/12.495/10.995 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage230.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 32, NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7693071,
NONZERO_TOTAL_BYTES_DU 1366840095, ALL_PHASE_DU_TOTAL 1367162926,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 10.858/12.362/10.862,
prior 10.895/12.399/10.899,
prior2 10.991/12.495/10.995,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status175
tmp/phase-release195 tmp/phase-hangsynth159
tmp/phase-shafix89 tmp/phase-assets218
tmp/phase-pitgate37 tmp/phase-push270
tmp/phase-tmpimage230
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-shafix89
tmp/stockxbl/xbl.elf,
delta arithmetic 7693071-7622866=70205,
1366840095-1366769890=70205, 1367162926-1367092721=70205,
32-30=2, 8-6=2, 24-24=0,
7431118848, 7432847360,
-1728512, 70205, 47323, 20958, 14.495, 13.873, 13.749, 11.638,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage230-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage230/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage230-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage230-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage230-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage230-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage230.py`,
`logs/phase-tmpimage230-*.log`.
