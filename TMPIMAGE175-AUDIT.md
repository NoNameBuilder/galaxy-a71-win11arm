# TMPIMAGE175 audit — `tmp/phase-*` census #175 (REPORT ONLY)

Lane TMPIMAGE175. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage175/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage175-*.log`.
Harness: `scripts/test-tmpimage175.py`.

Sources read: `TMPIMAGE174-AUDIT.md` (29 dirs excl. own, 5 nonzero
7617671 B depth≤2 / 1366764695 B du, 24 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 12.956h /
drivers2 14.460h / pack10 12.960h remaining then at
2026-12-12T07:29:15+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS167-AUDIT.md` sibling
snapshot-or-absent (PRESENT at probe and at endprobe
this lane, logs 9, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage175-census.log` (probe
2026-12-12T07:30:47+02:00, cutoff 2026-12-11T07:30:47+02:00;
end listdir re-check in same log 2026-12-12T07:30:47+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status137 audit PRESENT 49684 logs 5 scratch ABSENT;
release146 audit PRESENT 26897 logs 0 scratch ABSENT;
hangsynth126 audit ABSENT logs 1 scratch PRESENT;
shafix81 audit PRESENT 7903 logs 9 scratch ABSENT;
assets167 audit PRESENT 19734 logs 9 scratch ABSENT;
stockready32 audit ABSENT logs 2 scratch PRESENT;
push228 audit ABSENT logs 1 scratch PRESENT;
tmpimage175 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status137 phase-release146 phase-hangsynth126 phase-shafix81 phase-assets167 phase-stockready32 phase-push228 phase-tmpimage175.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (hangsynth126/stockready32/push228 present; status137/release146/shafix81/assets167 no dir at snapshot).
Own `phase-tmpimage175` excluded from counts.
Churn TMPIMAGE174 probe (07:29:15) -> this probe scan (07:30:47):
`phase-assets167`, `phase-health165`, `phase-status137` dirs gone vs TMPIMAGE174 census;
`phase-hangsynth126`, `phase-stockready32` dirs new at census snapshot vs TMPIMAGE174 census; `phase-push228` dir was endprobe-only in TMPIMAGE174, now snapshot-present;
guard trio + ipa + muperfect unchanged;
ASSETS167 audit PRESENT at probe (logs 9, scratch ABSENT) and at endprobe (same; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:30:47 -> 07:30:47: dir list unchanged (29 -> 29 excl. own, listdir only, no new/gone);
sibling snapshots probe vs endprobe identical (status137/release146/hangsynth126/shafix81/assets167/stockready32/push228/tmpimage175 identical audit/scratch/logs probe vs endprobe).

Disk watch: census-live DF_FREE_LIVE 7779987456 at probe
(census log). TMPIMAGE174 probe token 7786213376, TMPIMAGE173 probe token 7791624192, TMPIMAGE172 probe token 7800160256, TMPIMAGE171 probe token 7805325312, TMPIMAGE170 probe token 7810498560, TMPIMAGE169 probe token 7817240576, TMPIMAGE168 probe token 7826722816, TMPIMAGE167 probe token 7827406848, TMPIMAGE166 probe token 7837749248, TMPIMAGE165 probe token 7844392960, TMPIMAGE164 probe token 7852814336, TMPIMAGE163 probe token 7866617856, TMPIMAGE162 probe token 7867883520, ASSETS166 start token 7790510080, ASSETS166 end token 7790473216, ASSETS167 start token 7784042496, ASSETS167 end token 7783985152 carried here in arithmetic.
Arithmetic: 7779987456-7786213376=-6225920
Arithmetic: 7779987456-7791624192=-11636736
Arithmetic: 7779987456-7800160256=-20172800
Arithmetic: 7779987456-7805325312=-25337856
Arithmetic: 7779987456-7810498560=-30511104
Arithmetic: 7779987456-7817240576=-37253120
Arithmetic: 7779987456-7826722816=-46735360
Arithmetic: 7779987456-7827406848=-47419392
Arithmetic: 7779987456-7837749248=-57761792
Arithmetic: 7779987456-7844392960=-64405504
Arithmetic: 7779987456-7852814336=-72826880
Arithmetic: 7779987456-7866617856=-86630400
Arithmetic: 7779987456-7867883520=-87896064
Arithmetic: 7779987456-7790510080=-10522624
Arithmetic: 7779987456-7790473216=-10485760
Arithmetic: 7779987456-7784042496=-4055040
Arithmetic: 7779987456-7783985152=-3997696
Live free vs TMPIMAGE174 probe by -6225920 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7779987456 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7656557
- NONZERO_TOTAL_BYTES_DU 1366803581
- ALL_PHASE_DU_TOTAL 1367126412
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7779987456

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-174 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage175` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status137/release146/hangsynth126/shafix81/assets167/stockready32/push228 + own — hangsynth126/stockready32/push228 present, status137/release146/shafix81/assets167 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa; phase-health165 gone vs TMPIMAGE174 (was briefed ACTIVE zero); phase-status137 briefed ACTIVE but no dir at snapshot, supersedes status137 dir gone vs TMPIMAGE174; phase-release146 briefed ACTIVE but no dir at snapshot, supersedes release145 gone vs TMPIMAGE174; phase-hangsynth126 briefed ACTIVE (was no dir / context in TMPIMAGE174, now nonzero dir present); phase-shafix81 briefed ACTIVE but no dir at snapshot; phase-assets167 briefed ACTIVE but no dir at snapshot (dir gone vs TMPIMAGE174); phase-stockready32 briefed ACTIVE (now zero dir present); phase-push228 briefed ACTIVE (now zero dir present, was endprobe-only in TMPIMAGE174)).

## Delta vs TMPIMAGE174

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE174:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE174 census scan: `phase-assets167`, `phase-health165`, `phase-status137`.
New at census snapshot scan: `phase-hangsynth126`, `phase-stockready32` (+ `phase-push228` snapshot-present, was TMPIMAGE174 endprobe-only).
Changed continuing: none else (guard/ipa/muperfect unchanged; remaining continuing dirs zero unchanged); assets167 dir gone (briefed ACTIVE, no dir), status137 dir gone (briefed ACTIVE, no dir), hangsynth126 new nonzero ACTIVE, stockready32 new zero ACTIVE, push228 now snapshot zero ACTIVE.
Phase dirs excl. own 29 -> 29 (0; +3 snapshot-present vs TMPIMAGE174 scan (hangsynth126/stockready32/push228) -3 gone = 0; scan snapshot 29, endprobe 29).
Depth≤2 nonzero total 7617671 -> 7656557 (+38886; gone nonzero -2531 (phase-assets167 2531),
new nonzero +41417 (phase-hangsynth126 41417),
changed continuing +0,
new zero +2 dirs (phase-stockready32, phase-push228 vs scan),
gone zero +2 dirs (phase-health165, phase-status137) counted in zero delta below,
guard/ipa/muperfect delta 0,
net +38886).
Arithmetic: 7656557-7617671=38886
Arithmetic: 1366803581-1366764695=38886
Arithmetic: 1367126412-1367087526=38886
Arithmetic: 29-29=0
Arithmetic: 5-5=0
Arithmetic: 24-24=0
Arithmetic: 7617671+38886=7656557
Arithmetic: 1366764695+38886=1366803581
Arithmetic: 1367087526+38886=1367126412
Arithmetic: 41417-2531=38886
Arithmetic: 1668659+11997+41417+117808+5816676=7656557
Arithmetic: 929689528+430722241+41417+117808+6232587=1366803581
Arithmetic: 1366803581+322831=1367126412
DU nonzero total 1366764695 -> 1366803581 (+38886). All-phase du
total 1367087526 -> 1367126412 (+38886). Zero count 24 -> 24
(depth≤2; gone zero health165/status137, gone nonzero assets167, new nonzero hangsynth126, new zero stockready32/push228-vs-scan).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS167 audit PRESENT at probe and endprobe, scratch ABSENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:30:47. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.245h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.313h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.614h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.861h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.550h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.435h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.931h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.520h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.519h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.518h) |
| tmp/phase-hangsynth126 | 41417 | 41417 | 1 | 2026-12-12T07:30:05+02:00 | 2026-12-12T07:30:05+02:00 | ACTIVE briefed (<24h, 0.012h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.518h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.800h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.513h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.514h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.512h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.934h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.166h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.063h) |
| tmp/phase-push228 | 0 | 0 | 0 | 2026-12-12T07:29:16+02:00 | 2026-12-12T07:29:16+02:00 | ZERO ACTIVE briefed (<24h, 0.025h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.464h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.464h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.464h) |
| tmp/phase-stockready32 | 0 | 0 | 0 | 2026-12-12T07:30:17+02:00 | 2026-12-12T07:30:17+02:00 | ZERO ACTIVE briefed (<24h, 0.008h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.463h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.676h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.064h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.164h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.473h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status137 tmp/phase-release146 tmp/phase-shafix81 tmp/phase-assets167 no dir at snapshot scan.
Endprobe churn: +0 29 -> 29 excl. own (listdir only, no new/gone); sibling snapshots identical probe vs endprobe.
ASSETS167 sibling audit PRESENT at probe and at endprobe (logs 9, scratch ABSENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7656557 B; nonzero `du -sb` total
1366803581 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367126412 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.423h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.800h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.565h old); touch newest 2026-12-11T19:50:13+02:00 (11.676h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:30:47+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE174/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:30:47+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE174 tokens
(untouched vs TMPIMAGE174); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.931 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.435 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.934 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:30:47+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.931h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.435h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.934h remaining). Live depth≤2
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
status137/release146/hangsynth126/shafix81/assets167/stockready32/push228/tmpimage175 unless superseded explicitly); G4 path ≠ tmp/stockxbl
and tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.
Token: reclaim-after-crossings+G1..G6

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(ipa 19:42:46, touch 19:50:13, then fd10/pack10 20:26,
checkfix 20:39, winhostspec 21:20, drivers2 guard 21:56) —
re-census then. Prior TMPIMAGE174 hours 12.956/14.460/12.960 at
its probe, TMPIMAGE173 hours 12.984/14.488/12.987, TMPIMAGE172 hours 13.021/14.525/13.025 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage175.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7656557,
NONZERO_TOTAL_BYTES_DU 1366803581, ALL_PHASE_DU_TOTAL 1367126412,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.931/14.435/12.934,
prior 12.956/14.460/12.960,
prior 12.984/14.488/12.987,
prior 13.021/14.525/13.025,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status137
tmp/phase-release146 tmp/phase-hangsynth126
tmp/phase-shafix81 tmp/phase-assets167
tmp/phase-stockready32 tmp/phase-push228
tmp/phase-health165
tmp/phase-tmpimage175
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7656557-7617671=38886,
1366803581-1366764695=38886, 1367126412-1367087526=38886,
29-29=0, 5-5=0, 24-24=0,
7779987456, 7786213376, 7791624192, 7800160256,
38886, -6225920,
12.423, 11.800, 11.676, 9.565,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage175-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage175/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage175-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage175-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage175-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage175-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage175.py`,
`logs/phase-tmpimage175-*.log`.
