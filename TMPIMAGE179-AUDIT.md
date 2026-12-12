# TMPIMAGE179 audit — `tmp/phase-*` census #179 (REPORT ONLY)

Lane TMPIMAGE179. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage179/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage179-*.log`.
Harness: `scripts/test-tmpimage179.py`.

Sources read: `TMPIMAGE178-AUDIT.md` (30 dirs excl. own, 6 nonzero
7622013 B depth≤2 / 1366769037 B du, 24 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 12.853h /
drivers2 14.357h / pack10 12.857h remaining then at
2026-12-12T07:35:26+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS171-AUDIT.md` sibling
snapshot-or-absent (ABSENT at lane-start read attempt,
ABSENT at probe and at endprobe this lane, logs 3, scratch PRESENT;
see below).
Primary evidence: `logs/phase-tmpimage179-census.log` (probe
2026-12-12T07:37:07+02:00, cutoff 2026-12-11T07:37:07+02:00;
end listdir re-check in same log 2026-12-12T07:37:08+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status140 audit ABSENT logs 1 scratch PRESENT;
release148 audit PRESENT 28521 logs 2 scratch PRESENT;
hangsynth128 audit ABSENT logs 0 scratch PRESENT;
health167 audit PRESENT 19111 logs 20 scratch ABSENT;
assets171 audit ABSENT logs 3 scratch PRESENT;
pitgate27 audit PRESENT 8489 logs 6 scratch ABSENT;
push231 audit PRESENT 4179 logs 3 scratch ABSENT;
tmpimage179 audit ABSENT logs 0 scratch PRESENT;
ACTIVE_NAMES phase-status140 phase-release148 phase-hangsynth128 phase-health167 phase-assets171 phase-pitgate27 phase-push231 phase-tmpimage179.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed slots excl. own (assets171/hangsynth128/release148/status140 present; health167/pitgate27/push231 no dir at snapshot).
Own `phase-tmpimage179` excluded from counts.
Churn TMPIMAGE178 probe (07:35:26) -> this probe scan (07:37:07):
`phase-assets170`, `phase-health167`, `phase-push231`, `phase-status139` dirs gone vs TMPIMAGE178 census;
`phase-assets171`, `phase-hangsynth128`, `phase-release148`, `phase-status140` dirs new at census snapshot vs TMPIMAGE178 census;
guard trio + ipa + muperfect unchanged;
ASSETS171 audit ABSENT at lane-start read, at probe (logs 3, scratch PRESENT) and at endprobe (same; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:37:07 -> 07:37:08: dir list unchanged (30 -> 30 excl. own, listdir only, no new/gone);
sibling snapshots probe vs endprobe identical for all (audit/size/logs/scratch identical).

Disk watch: census-live DF_FREE_LIVE 7766089728 at probe
(census log). TMPIMAGE178 probe token 7765405696, TMPIMAGE177 probe token 7772409856, TMPIMAGE176 probe token 7776866304, TMPIMAGE175 probe token 7779987456, TMPIMAGE174 probe token 7786213376, TMPIMAGE173 probe token 7791624192, TMPIMAGE172 probe token 7800160256, TMPIMAGE171 probe token 7805325312, TMPIMAGE170 probe token 7810498560, TMPIMAGE169 probe token 7817240576, TMPIMAGE168 probe token 7826722816, TMPIMAGE167 probe token 7827406848, TMPIMAGE166 probe token 7837749248, TMPIMAGE165 probe token 7844392960, TMPIMAGE164 probe token 7852814336, TMPIMAGE163 probe token 7866617856, TMPIMAGE162 probe token 7867883520, ASSETS166 start token 7790510080, ASSETS166 end token 7790473216, ASSETS167 start token 7784042496, ASSETS167 end token 7783985152, ASSETS168 start token 7778562048, ASSETS168 end token 7778308096, ASSETS169 start token 7774556160, ASSETS169 end token 7778258944 carried here in arithmetic.
Arithmetic: 7766089728-7765405696=684032
Arithmetic: 7766089728-7772409856=-6320128
Arithmetic: 7766089728-7776866304=-10776576
Arithmetic: 7766089728-7779987456=-13897728
Arithmetic: 7766089728-7786213376=-20123648
Arithmetic: 7766089728-7791624192=-25534464
Arithmetic: 7766089728-7800160256=-34070528
Arithmetic: 7766089728-7805325312=-39235584
Arithmetic: 7766089728-7810498560=-44408832
Arithmetic: 7766089728-7817240576=-51150848
Arithmetic: 7766089728-7826722816=-60633088
Arithmetic: 7766089728-7827406848=-61317120
Arithmetic: 7766089728-7837749248=-71659520
Arithmetic: 7766089728-7844392960=-78303232
Arithmetic: 7766089728-7852814336=-86724608
Arithmetic: 7766089728-7866617856=-100528128
Arithmetic: 7766089728-7867883520=-101793792
Arithmetic: 7766089728-7790510080=-24420352
Arithmetic: 7766089728-7790473216=-24383488
Arithmetic: 7766089728-7784042496=-17952768
Arithmetic: 7766089728-7783985152=-17895424
Arithmetic: 7766089728-7778562048=-12472320
Arithmetic: 7766089728-7778308096=-12218368
Arithmetic: 7766089728-7774556160=-8466432
Arithmetic: 7766089728-7778258944=-12169216
Live free vs TMPIMAGE178 probe by 684032 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7766089728 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7652797
- NONZERO_TOTAL_BYTES_DU 1366799821
- ALL_PHASE_DU_TOTAL 1367122652
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7766089728

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-178 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage179` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status140/release148/hangsynth128/health167/assets171/pitgate27/push231 + own — status140/release148/hangsynth128/assets171 present, health167/pitgate27/push231 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa; phase-status140 briefed ACTIVE zero present, supersedes status139 gone vs TMPIMAGE178; phase-release148 briefed ACTIVE zero present; phase-hangsynth128 briefed ACTIVE nonzero present; phase-health167 briefed ACTIVE but no dir at snapshot (audit PRESENT 19111); phase-assets171 briefed ACTIVE nonzero present; phase-pitgate27 briefed ACTIVE but no dir at snapshot (audit PRESENT 8489); phase-push231 briefed ACTIVE but no dir at snapshot (audit PRESENT 4179), supersedes push231 dir gone vs TMPIMAGE178).

## Delta vs TMPIMAGE178

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE178:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE178 census scan: `phase-assets170`, `phase-health167`, `phase-push231`, `phase-status139`.
New at census snapshot scan: `phase-assets171`, `phase-hangsynth128`, `phase-release148`, `phase-status140`.
Changed continuing: none (guard/ipa/muperfect unchanged; remaining continuing dirs zero unchanged); assets170 gone (superseded by assets171), health167 gone vs TMPIMAGE178 (briefed ACTIVE no dir), push231 gone vs TMPIMAGE178 (briefed ACTIVE no dir), status139 gone (superseded by status140); assets171 new nonzero ACTIVE, hangsynth128 new nonzero ACTIVE, release148 new zero ACTIVE, status140 new zero ACTIVE.
Phase dirs excl. own 30 -> 30 (+0; +4 new (assets171, hangsynth128, release148, status140) -4 gone (assets170, health167, push231, status139) = +0; scan snapshot 30, endprobe 30).
Depth≤2 nonzero total 7622013 -> 7652797 (+30784; gone nonzero -6873 (2601 (phase-assets170 2601), 4272 (phase-status139 4272)),
new nonzero +37657 (2738 (phase-assets171 2738), 34919 (phase-hangsynth128 34919)),
changed continuing +0,
new zero +2 dirs (phase-release148/phase-status140),
gone zero -2 dirs (phase-health167/phase-push231) counted in zero delta below,
guard/ipa/muperfect delta 0,
net +30784).
Arithmetic: 7652797-7622013=30784
Arithmetic: 1366799821-1366769037=30784
Arithmetic: 1367122652-1367091868=30784
Arithmetic: 30-30=0
Arithmetic: 6-6=0
Arithmetic: 24-24=0
Arithmetic: 7622013+30784=7652797
Arithmetic: 1366769037+30784=1366799821
Arithmetic: 1367091868+30784=1367122652
Arithmetic: 2601+4272=6873
Arithmetic: 2738+34919=37657
Arithmetic: -6873+37657=30784
Arithmetic: 1668659+11997+117808+5816676+2738+34919=7652797
Arithmetic: 929689528+430722241+117808+6232587+2738+34919=1366799821
Arithmetic: 1366799821+322831=1367122652
DU nonzero total 1366769037 -> 1366799821 (+30784). All-phase du
total 1367091868 -> 1367122652 (+30784). Zero count 24 -> 24
(depth≤2; gone zero health167/push231, gone nonzero assets170/status139, new nonzero assets171/hangsynth128, new zero release148/status140).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS171 audit ABSENT at lane-start read, at probe and at endprobe, scratch PRESENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:37:07. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.350h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.418h) |
| tmp/phase-assets171 | 2738 | 2738 | 1 | 2026-12-12T07:36:16+02:00 | 2026-12-12T07:36:16+02:00 | ACTIVE briefed (<24h, 0.014h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.719h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.967h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.655h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.329h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.825h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.625h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.625h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.624h) |
| tmp/phase-hangsynth128 | 34919 | 34919 | 1 | 2026-12-12T07:36:23+02:00 | 2026-12-12T07:36:47+02:00 | ACTIVE briefed (<24h, 0.005h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.624h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.906h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.618h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.619h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.618h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.829h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.271h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.169h) |
| tmp/phase-release148 | 0 | 0 | 0 | 2026-12-12T07:36:14+02:00 | 2026-12-12T07:36:14+02:00 | ZERO ACTIVE briefed (<24h, 0.014h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.570h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.570h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.569h) |
| tmp/phase-status140 | 0 | 0 | 0 | 2026-12-12T07:36:57+02:00 | 2026-12-12T07:36:57+02:00 | ZERO ACTIVE briefed (<24h, 0.003h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.569h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.782h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.169h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.269h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.579h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-health167 tmp/phase-pitgate27 tmp/phase-push231 no dir at snapshot scan.
Endprobe churn: +0 30 -> 30 excl. own (listdir only, no new/gone); sibling snapshots identical probe vs endprobe.
ASSETS171 sibling audit ABSENT at lane-start read, at probe and at endprobe (logs 3, scratch PRESENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
4 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7652797 B; nonzero `du -sb` total
1366799821 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367122652 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.528h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.906h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.671h old); touch newest 2026-12-11T19:50:13+02:00 (11.782h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:37:07+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE178/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:37:07+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE178 tokens
(untouched vs TMPIMAGE178); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.825 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.329 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.829 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:37:07+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.825h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.329h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.829h remaining). Live depth≤2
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
status140/release148/hangsynth128/health167/assets171/pitgate27/push231/tmpimage179 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE178 hours 12.853/14.357/12.857 at its probe, TMPIMAGE177 hours 12.877/14.381/12.881, TMPIMAGE176 hours 12.907/14.411/12.911, TMPIMAGE175 hours 12.931/14.435/12.934, TMPIMAGE174 hours 12.956/14.460/12.960, TMPIMAGE173 hours 12.984/14.488/12.987, TMPIMAGE172 hours 13.021/14.525/13.025 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage179.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7652797,
NONZERO_TOTAL_BYTES_DU 1366799821, ALL_PHASE_DU_TOTAL 1367122652,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.825/14.329/12.829,
prior 12.853/14.357/12.857,
prior 12.877/14.381/12.881,
prior 12.907/14.411/12.911,
prior 12.931/14.435/12.934,
prior 12.956/14.460/12.960,
prior 12.984/14.488/12.987,
prior 13.021/14.525/13.025,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status140
tmp/phase-release148 tmp/phase-hangsynth128
tmp/phase-health167 tmp/phase-assets171
tmp/phase-pitgate27 tmp/phase-push231
tmp/phase-tmpimage179
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7652797-7622013=30784,
1366799821-1366769037=30784, 1367122652-1367091868=30784,
30-30=0, 6-6=0, 24-24=0,
7766089728, 7765405696, 7772409856, 7776866304, 7779987456, 7786213376, 7791624192, 7800160256,
30784, 684032,
12.528, 11.906, 11.782, 9.671,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage179-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage179/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage179-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage179-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage179-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage179-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage179.py`,
`logs/phase-tmpimage179-*.log`.
