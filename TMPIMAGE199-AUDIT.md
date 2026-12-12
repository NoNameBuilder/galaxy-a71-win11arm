# TMPIMAGE199 audit — `tmp/phase-*` census #199 (REPORT ONLY)

Lane TMPIMAGE199. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage199/` (census script, removed
at end, verified absent; project scratch ABSENT at endprobe).
Logs: `logs/phase-tmpimage199-*.log`.
Harness: `scripts/test-tmpimage199.py`.

Sources read: `TMPIMAGE198-AUDIT.md` (31 dirs excl. own, 7 nonzero
 7628005 B depth≤2 / 1366775029 B du, 24 zero, stale 0,
 stockxbl keeper 4194304 B; HOLD trio fd10 12.183h /
 drivers2 13.688h / pack10 12.187h remaining then at
 2026-12-12T08:15:36+02:00 probe, crossings TODAY
 2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
 drivers2 / 2026-12-12T20:26:51+02:00 pack10,
 conditional 1366644356 B), `ASSETS192-AUDIT.md` sibling
 snapshot-or-absent (ABSENT at probe 0 B, logs 3, scratch PRESENT, ABSENT at endprobe 0 B, logs 3, scratch PRESENT; see below).
Primary evidence: `logs/phase-tmpimage199-census.log` (probe
 2026-12-12T08:17:04+02:00, cutoff 2026-12-11T08:17:04+02:00;
 end listdir re-check in same log 2026-12-12T08:17:05+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status154 audit ABSENT logs 1 scratch PRESENT;
release168 audit PRESENT 30748 logs 5 scratch ABSENT;
hangsynth141 audit ABSENT logs 5 scratch ABSENT;
health186 audit PRESENT 22523 logs 19 scratch ABSENT;
assets192 audit ABSENT logs 3 scratch PRESENT;
photorec32 audit PRESENT 12253 logs 2 scratch PRESENT;
push246 audit PRESENT 4323 logs 5 scratch ABSENT;
tmpimage199 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status154 phase-release168 phase-hangsynth141 phase-health186 phase-assets192 phase-photorec32 phase-push246 phase-tmpimage199.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 3 of 7 briefed slots excl. own (assets192/photorec32/status154 present; release168/hangsynth141/health186/push246 no dir at snapshot).
Own `phase-tmpimage199` excluded from counts.
Churn TMPIMAGE198 probe (08:15:36) -> this probe scan (08:17:04):
`phase-assets191`, `phase-devsess34`, `phase-push246`, `phase-release168`, `phase-status153` dirs gone vs TMPIMAGE198 census;
`phase-assets192`, `phase-photorec32`, `phase-release169`, `phase-status154` dirs new at census snapshot vs TMPIMAGE198 census;
guard trio + ipa + muperfect unchanged;
ASSETS192 audit ABSENT at probe (0 B, logs 3, scratch PRESENT) and at endprobe (0 B, logs 3, scratch PRESENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Note pre-census ls 2026-12-12T08:16:46+02:00 also showed phase-hangsynth141 + phase-push246 present; both gone by scan (churn).
Churn volatile during census minutes — snapshot only.
Endprobe churn 08:17:04 -> 08:17:05: dir list 30 -> 30 excl. own (+0, listdir only, no sizes);
sibling snapshots probe vs endprobe identical.
Endprobe siblings: status154 ABSENT logs 1; release168 PRESENT 30748 logs 5; hangsynth141 ABSENT logs 5; health186 PRESENT 22523 logs 19; assets192 ABSENT logs 3; photorec32 PRESENT 12253 logs 2; push246 PRESENT 4323 logs 5; tmpimage199 ABSENT logs 1.

Disk watch: census-live DF_FREE_LIVE 7632617472 at probe
(census log). TMPIMAGE198 probe token 7644282880, TMPIMAGE197 probe token 7643394048, TMPIMAGE196 probe token 7655653376, TMPIMAGE195 probe token 7659597824, TMPIMAGE194 probe token 7668420608, TMPIMAGE193 probe token 7670980608, TMPIMAGE192 probe token 7678676992, TMPIMAGE191 probe token 7659601920, TMPIMAGE190 probe token 7688757248, TMPIMAGE189 probe token 7702106112, TMPIMAGE188 probe token 7712190464, TMPIMAGE187 probe token 7719309312, TMPIMAGE186 probe token 7721402368, TMPIMAGE185 probe token 7729848320, TMPIMAGE184 probe token 7729963008, TMPIMAGE183 probe token 7738093568, TMPIMAGE182 probe token 7739711488, TMPIMAGE181 probe token 7757783040, TMPIMAGE180 probe token 7763193856 carried here in arithmetic.
Arithmetic: 7632617472-7644282880=-11665408
Arithmetic: 7632617472-7643394048=-10776576
Arithmetic: 7632617472-7655653376=-23035904
Arithmetic: 7632617472-7659597824=-26980352
Arithmetic: 7632617472-7668420608=-35803136
Arithmetic: 7632617472-7670980608=-38363136
Arithmetic: 7632617472-7678676992=-46059520
Arithmetic: 7632617472-7659601920=-26984448
Arithmetic: 7632617472-7688757248=-56139776
Arithmetic: 7632617472-7702106112=-69488640
Arithmetic: 7632617472-7712190464=-79572992
Arithmetic: 7632617472-7719309312=-86691840
Arithmetic: 7632617472-7721402368=-88784896
Arithmetic: 7632617472-7729848320=-97230848
Arithmetic: 7632617472-7729963008=-97345536
Arithmetic: 7632617472-7738093568=-105476096
Arithmetic: 7632617472-7739711488=-107094016
Arithmetic: 7632617472-7757783040=-125165568
Arithmetic: 7632617472-7763193856=-130576384
Live free vs TMPIMAGE198 probe by -11665408 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7632617472 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7625515
- NONZERO_TOTAL_BYTES_DU 1366772539
- ALL_PHASE_DU_TOTAL 1367095370
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7632617472

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-198 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2, and briefed present photorec32 zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage199` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status154/release168/hangsynth141/health186/assets192/photorec32/push246 + own — assets192/photorec32/status154 present, release168/hangsynth141/health186/push246 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-release169).

## Delta vs TMPIMAGE198

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE198:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE198 census scan: `phase-assets191`, `phase-devsess34`, `phase-push246`, `phase-release168`, `phase-status153`.
New at census snapshot scan: `phase-assets192`, `phase-photorec32`, `phase-release169`, `phase-status154`.
Changed continuing: guard/ipa/muperfect delta 0; no continuing nonzero dir size changed.
Phase dirs excl. own 31 -> 30 (-1; +4 new (assets192, photorec32, release169, status154) -5 gone (assets191, devsess34, push246, release168, status153) = -1; scan snapshot 30, endprobe 30).
Depth≤2 nonzero total 7628005 -> 7625515 (-2490; gone nonzero -12865,
new nonzero +10375 (3687 (phase-assets192) + 6688 (phase-status154)),
changed continuing +0,
gone zero -2 dirs (phase-devsess34, phase-push246),
new zero +2 dirs (phase-photorec32, phase-release169),
guard/ipa/muperfect delta 0,
net -2490).
Arithmetic: 7625515-7628005=-2490
Arithmetic: 1366772539-1366775029=-2490
Arithmetic: 1367095370-1367097860=-2490
Arithmetic: 30-31=-1
Arithmetic: 6-7=-1
Arithmetic: 24-24=0
Arithmetic: 7628005-2490=7625515
Arithmetic: 3687+6688=10375
Arithmetic: 2855+4123+5887=12865
Arithmetic: 10375-12865=-2490
Arithmetic: 11997+1668659+117808+5816676+3687+6688=7625515
Arithmetic: 430722241+929689528+117808+6232587+3687+6688=1366772539
Arithmetic: 1366772539+322831=1367095370
DU nonzero total 1366775029 -> 1366772539 (-2490). All-phase du
total 1367097860 -> 1367095370 (-2490). Zero count 24 -> 24
(depth≤2; gone zero devsess34/push246, new zero photorec32/release169, new nonzero assets192/status154, gone nonzero assets191/release168/status153).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS192 audit ABSENT at probe and at endprobe, scratch PRESENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 08:17:04. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.016h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.084h) |
| tmp/phase-assets192 | 3687 | 3687 | 1 | 2026-12-12T08:16:36+02:00 | 2026-12-12T08:16:36+02:00 | ACTIVE briefed (<24h, 0.008h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.385h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.633h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.321h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.663h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.159h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.291h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.291h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.290h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.290h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.572h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.284h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.285h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.284h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.163h remaining) |
| tmp/phase-photorec32 | 0 | 0 | 0 | 2026-12-12T08:16:54+02:00 | 2026-12-12T08:16:54+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.003h) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.937h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.835h) |
| tmp/phase-release169 | 0 | 0 | 0 | 2026-12-12T08:17:03+02:00 | 2026-12-12T08:17:03+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.000h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.236h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.236h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.235h) |
| tmp/phase-status154 | 6688 | 6688 | 1 | 2026-12-12T08:16:08+02:00 | 2026-12-12T08:16:08+02:00 | ACTIVE briefed (<24h, 0.016h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.235h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.448h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.835h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.935h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.245h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release168 tmp/phase-hangsynth141 tmp/phase-health186 tmp/phase-push246 no dir at snapshot scan.
Endprobe churn: +0 30 -> 30 excl. own (listdir only); sibling snapshots probe vs endprobe identical.
ASSETS192 sibling audit ABSENT at probe and at endprobe (0 B, logs 3 -> 3, scratch PRESENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 3 of 7 briefed slots excl. own at snapshot scan; endprobe 30 excl. own).
Nonzero depth≤2 total 7625515 B; nonzero `du -sb` total
 1366772539 B (fd10 + drivers2 deep trees dominate; muperfect
 du 322831 below depth2 excluded from nonzero-depth2 total —
 incl. it all-phase du total 1367095370 B). Oldest dir is
 phase-drivers2 2026-12-11T19:05:26+02:00 (13.194h old);
 oldest depth≤2 newest
 (excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.572h old);
 drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
 (10.337h old); touch newest 2026-12-11T19:50:13+02:00 (12.448h old);
 every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:17:04+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE198/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:17:04+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE198 tokens
(untouched vs TMPIMAGE198); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.159 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.663 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.163 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:17:04+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.159h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.663h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.163h remaining). Live depth≤2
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
status154/release168/hangsynth141/health186/assets192/photorec32/push246/tmpimage199 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE198 hours 12.183/13.688/12.187 at its probe, TMPIMAGE197 hours 12.212/13.716/12.216, TMPIMAGE196 hours 12.245/13.749/12.249, TMPIMAGE195 hours 12.282/13.786/12.286, TMPIMAGE194 hours 12.323/13.827/12.327, TMPIMAGE193 hours 12.354/13.858/12.358, TMPIMAGE192 hours 12.405/13.909/12.409, TMPIMAGE191 hours 12.441/13.945/12.445, TMPIMAGE190 hours 12.464/13.969/12.468, TMPIMAGE189 hours 12.499/14.003/12.502, TMPIMAGE188 hours 12.540/14.044/12.544, TMPIMAGE187 hours 12.565/14.069/12.569, TMPIMAGE186 hours 12.606/14.110/12.610, TMPIMAGE185 hours 12.631/14.135/12.635, TMPIMAGE184 hours 12.668/14.172/12.672, TMPIMAGE183 hours 12.696/14.200/12.700 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage199.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7625515,
NONZERO_TOTAL_BYTES_DU 1366772539, ALL_PHASE_DU_TOTAL 1367095370,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.159/13.663/12.163,
prior 12.183/13.688/12.187,
prior 12.212/13.716/12.216,
prior 12.245/13.749/12.249,
prior 12.282/13.786/12.286,
prior 12.323/13.827/12.327,
prior 12.354/13.858/12.358,
prior 12.405/13.909/12.409,
prior 12.441/13.945/12.445,
prior 12.464/13.969/12.468,
prior 12.499/14.003/12.502,
prior 12.540/14.044/12.544,
prior 12.565/14.069/12.569,
prior 12.606/14.110/12.610,
prior 12.631/14.135/12.635,
prior 12.668/14.172/12.672,
prior 12.696/14.200/12.700,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status154
tmp/phase-release168 tmp/phase-hangsynth141
tmp/phase-health186 tmp/phase-assets192
tmp/phase-photorec32 tmp/phase-push246
tmp/phase-tmpimage199
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets192 tmp/phase-status154 tmp/phase-release169
tmp/phase-assets191 tmp/phase-devsess34 tmp/phase-status153
tmp/stockxbl/xbl.elf,
delta arithmetic 7625515-7628005=-2490,
1366772539-1366775029=-2490, 1367095370-1367097860=-2490,
30-31=-1, 6-7=-1, 24-24=0,
7632617472, 7644282880, 7643394048, 7655653376, 7659597824, 7668420608, 7670980608, 7678676992, 7659601920, 7688757248, 7702106112, 7712190464, 7719309312, 7721402368, 7729848320, 7729963008, 7738093568, 7739711488, 7757783040, 7763193856,
-11665408, -2490,
13.194, 12.572, 12.448, 10.337,
30748, 22523, 12253, 4323,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage199-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage199/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage199-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage199-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage199-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage199-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage199.py`,
`logs/phase-tmpimage199-*.log`.
