# TMPIMAGE174 audit — `tmp/phase-*` census #174 (REPORT ONLY)

Lane TMPIMAGE174. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage174/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage174-*.log`.
Harness: `scripts/test-tmpimage174.py`.

Sources read: `TMPIMAGE173-AUDIT.md` (29 dirs excl. own, 6 nonzero
7694029 B depth≤2 / 1366841053 B du, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 12.984h /
drivers2 14.488h / pack10 12.987h remaining then at
2026-12-12T07:27:36+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS166-AUDIT.md` sibling
snapshot-or-absent (PRESENT at probe and at endprobe
this lane, logs 9, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage174-census.log` (probe
2026-12-12T07:29:15+02:00, cutoff 2026-12-11T07:29:15+02:00;
end listdir re-check in same log 2026-12-12T07:29:16+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status137 audit ABSENT logs 1 scratch PRESENT;
release145 audit PRESENT 26897 logs 3 scratch PRESENT;
hangsynth125 audit ABSENT logs 6 scratch ABSENT
(root `HANGSYNTH125-AUDIT.md` ABSENT);
health165 audit ABSENT logs 16 scratch PRESENT;
assets166 audit PRESENT 19013 logs 9 scratch ABSENT;
photorec27 audit PRESENT 12896 logs 6 scratch ABSENT;
push227 audit PRESENT 4487 logs 4 scratch ABSENT;
tmpimage174 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status137 phase-release145 phase-hangsynth125 phase-health165 phase-assets166 phase-photorec27 phase-push227 phase-tmpimage174.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
2 of 7 briefed slots excl. own (status137/health165 present; release145/hangsynth125/assets166/photorec27/push227 no dir at snapshot).
Own `phase-tmpimage174` excluded from counts.
Churn TMPIMAGE173 probe (07:27:36) -> this probe scan (07:29:15):
`phase-hangsynth125`, `phase-push227`, `phase-status136` dirs gone vs TMPIMAGE173 census;
`phase-assets167`, `phase-health165`, `phase-status137` dirs new at census snapshot vs TMPIMAGE173 census;
guard trio + ipa + muperfect unchanged;
ASSETS166 audit PRESENT at probe (logs 9, scratch ABSENT) and at endprobe (same; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:29:15 -> 07:29:16: dir list +1 (29 -> 30 excl. own, listdir only, new phase-push228);
sibling snapshots probe vs endprobe differ only release145 scratch PRESENT -> ABSENT (status137/hangsynth125/health165/assets166/photorec27/push227/tmpimage174 identical audit/scratch/logs probe vs endprobe).

Disk watch: census-live DF_FREE_LIVE 7786213376 at probe
(census log). TMPIMAGE173 probe token 7791624192, TMPIMAGE172 probe token 7800160256, TMPIMAGE171 probe token 7805325312, TMPIMAGE170 probe token 7810498560, TMPIMAGE169 probe token 7817240576, TMPIMAGE168 probe token 7826722816, TMPIMAGE167 probe token 7827406848, TMPIMAGE166 probe token 7837749248, TMPIMAGE165 probe token 7844392960, TMPIMAGE164 probe token 7852814336, TMPIMAGE163 probe token 7866617856, TMPIMAGE162 probe token 7867883520, ASSETS166 start token 7790510080, ASSETS166 end token 7790473216 carried here in arithmetic.
Arithmetic: 7786213376-7791624192=-5410816
Arithmetic: 7786213376-7800160256=-13946880
Arithmetic: 7786213376-7805325312=-19111936
Arithmetic: 7786213376-7810498560=-24285184
Arithmetic: 7786213376-7817240576=-31027200
Arithmetic: 7786213376-7826722816=-40509440
Arithmetic: 7786213376-7827406848=-41193472
Arithmetic: 7786213376-7837749248=-51535872
Arithmetic: 7786213376-7844392960=-58179584
Arithmetic: 7786213376-7852814336=-66600960
Arithmetic: 7786213376-7866617856=-80404480
Arithmetic: 7786213376-7867883520=-81670144
Arithmetic: 7786213376-7790510080=-4296704
Arithmetic: 7786213376-7790473216=-4259840
Live free vs TMPIMAGE173 probe by -5410816 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7786213376 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7617671
- NONZERO_TOTAL_BYTES_DU 1366764695
- ALL_PHASE_DU_TOTAL 1367087526
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7786213376

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-173 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage174` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status137/release145/hangsynth125/health165/assets166/photorec27/push227 + own — status137/health165 present, release145/hangsynth125/assets166/photorec27/push227 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa; phase-assets167 ACTIVE-UNKNOWN this lane (not briefed — briefed assets166 has no dir at snapshot); phase-status137 briefed ACTIVE supersedes status136 gone vs TMPIMAGE173; phase-release145 briefed ACTIVE but no dir at snapshot, supersedes release144 gone vs TMPIMAGE173; phase-hangsynth125 briefed ACTIVE but no dir at snapshot, supersedes hangsynth125 dir gone vs TMPIMAGE173; phase-health165 briefed ACTIVE (was no dir / ACTIVE-UNKNOWN context in TMPIMAGE173, now zero dir present); phase-assets166 briefed ACTIVE but no dir at snapshot; phase-photorec27 briefed ACTIVE but no dir at snapshot; phase-push227 briefed ACTIVE but no dir at snapshot (dir gone vs TMPIMAGE173, phase-push228 appears only at endprobe)).

## Delta vs TMPIMAGE173

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE173:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE173 census scan: `phase-hangsynth125`, `phase-push227`, `phase-status136`.
New at census snapshot scan: `phase-assets167`, `phase-health165`, `phase-status137`.
Endprobe-only new (after snapshot scan, excluded from snapshot counts): `phase-push228`.
Changed continuing: none else (guard/ipa/muperfect unchanged; remaining continuing dirs zero unchanged); status136 superseded by status137, hangsynth125 dir gone (briefed ACTIVE, no dir), push227 dir gone (briefed ACTIVE, no dir at snapshot; push228 endprobe only), assets167 new ACTIVE-UNKNOWN (assets166 briefed, no dir).
Phase dirs excl. own 29 -> 29 (0; +3 new -3 gone = 0; scan snapshot 29, endprobe 30).
Depth≤2 nonzero total 7694029 -> 7617671 (-76358; gone nonzero -78889 (phase-hangsynth125 36684 + phase-status136 42205),
new nonzero +2531 (phase-assets167 2531),
changed continuing +0,
new zero +2 dirs (phase-health165, phase-status137),
gone zero +1 dir (phase-push227) counted in zero delta below,
guard/ipa/muperfect delta 0,
net -76358).
Arithmetic: 7617671-7694029=-76358
Arithmetic: 1366764695-1366841053=-76358
Arithmetic: 1367087526-1367163884=-76358
Arithmetic: 29-29=0
Arithmetic: 5-6=-1
Arithmetic: 24-23=1
Arithmetic: 7694029-76358=7617671
Arithmetic: 1366841053-76358=1366764695
Arithmetic: 1367163884-76358=1367087526
Arithmetic: 36684+42205=78889
Arithmetic: 78889-2531=76358
Arithmetic: 1668659+11997+5816676+117808+2531=7617671
Arithmetic: 929689528+430722241+6232587+117808+2531=1366764695
Arithmetic: 1366764695+322831=1367087526
DU nonzero total 1366841053 -> 1366764695 (-76358). All-phase du
total 1367163884 -> 1367087526 (-76358). Zero count 23 -> 24
(depth≤2; gone zero push227, gone nonzero hangsynth125/status136, new nonzero assets167, new zero health165/status137).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS166 audit PRESENT at probe and endprobe, scratch ABSENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:29:15. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.219h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.287h) |
| tmp/phase-assets167 | 2531 | 2531 | 1 | 2026-12-12T07:29:12+02:00 | 2026-12-12T07:29:12+02:00 | ACTIVE-UNKNOWN (<24h, 0.001h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.588h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.836h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.524h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.460h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.956h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.494h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.494h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.493h) |
| tmp/phase-health165 | 0 | 0 | 0 | 2026-12-12T07:28:01+02:00 | 2026-12-12T07:28:01+02:00 | ZERO ACTIVE briefed (<24h, 0.021h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.493h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.775h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.487h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.488h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.487h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.960h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.140h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.038h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.439h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.439h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.438h) |
| tmp/phase-status137 | 0 | 0 | 0 | 2026-12-12T07:29:00+02:00 | 2026-12-12T07:29:00+02:00 | ZERO ACTIVE briefed (<24h, 0.004h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.438h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.651h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.038h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.138h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.448h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release145 tmp/phase-hangsynth125 tmp/phase-assets166 tmp/phase-photorec27 tmp/phase-push227 no dir at snapshot scan.
Endprobe churn: +1 29 -> 30 excl. own (listdir only, new phase-push228); sibling snapshots differ only release145 scratch PRESENT -> ABSENT.
ASSETS166 sibling audit PRESENT at probe and at endprobe (logs 9, scratch ABSENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
2 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7617671 B; nonzero `du -sb` total
1366764695 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367087526 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.397h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.775h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.540h old); touch newest 2026-12-11T19:50:13+02:00 (11.651h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:29:15+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE173/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:29:15+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE173 tokens
(untouched vs TMPIMAGE173); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.956 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.460 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.960 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:29:15+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.956h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.460h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.960h remaining). Live depth≤2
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
status137/release145/hangsynth125/health165/assets166/photorec27/push227/tmpimage174 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE173 hours 12.984/14.488/12.987 at
its probe, TMPIMAGE172 hours 13.021/14.525/13.025, TMPIMAGE171 hours 13.042/14.546/13.046 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage174.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7617671,
NONZERO_TOTAL_BYTES_DU 1366764695, ALL_PHASE_DU_TOTAL 1367087526,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.956/14.460/12.960,
prior 12.984/14.488/12.987,
prior 13.021/14.525/13.025,
prior 13.042/14.546/13.046,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status137
tmp/phase-release145 tmp/phase-hangsynth125
tmp/phase-health165 tmp/phase-assets166
tmp/phase-photorec27 tmp/phase-push227
tmp/phase-assets167 tmp/phase-push228
tmp/phase-status136
tmp/phase-tmpimage174
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7617671-7694029=-76358,
1366764695-1366841053=-76358, 1367087526-1367163884=-76358,
29-29=0, 5-6=-1, 24-23=1,
7786213376, 7791624192, 7800160256, 7805325312,
-76358, -5410816,
12.397, 11.775, 11.651, 9.540,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage174-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage174/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage174-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage174-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage174-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage174-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage174.py`,
`logs/phase-tmpimage174-*.log`.
