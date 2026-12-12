# TMPIMAGE178 audit — `tmp/phase-*` census #178 (REPORT ONLY)

Lane TMPIMAGE178. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage178/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage178-*.log`.
Harness: `scripts/test-tmpimage178.py`.

Sources read: `TMPIMAGE177-AUDIT.md` (28 dirs excl. own, 5 nonzero
7687313 B depth≤2 / 1366834337 B du, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 12.877h /
drivers2 14.381h / pack10 12.881h remaining then at
2026-12-12T07:33:59+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS170-AUDIT.md` sibling
snapshot-or-absent (ABSENT at lane-start read attempt,
PRESENT at pre-probe check and at probe and at endprobe
this lane, 22714 B, logs 3, scratch PRESENT; see below).
Primary evidence: `logs/phase-tmpimage178-census.log` (probe
2026-12-12T07:35:26+02:00, cutoff 2026-12-11T07:35:26+02:00;
end listdir re-check in same log 2026-12-12T07:35:26+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status139 audit PRESENT 45260 logs 1 scratch PRESENT;
release147 audit PRESENT 27835 logs 6 scratch ABSENT;
hangsynth128 audit ABSENT logs 0 scratch ABSENT;
health167 audit ABSENT logs 15 scratch PRESENT;
assets170 audit PRESENT 22714 logs 3 scratch PRESENT;
pitgate27 audit ABSENT logs 0 scratch ABSENT;
push231 audit ABSENT logs 0 scratch PRESENT;
tmpimage178 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status139 phase-release147 phase-hangsynth128 phase-health167 phase-assets170 phase-pitgate27 phase-push231 phase-tmpimage178.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed slots excl. own (status139/health167/assets170/push231 present; release147/hangsynth128/pitgate27 no dir at snapshot).
Own `phase-tmpimage178` excluded from counts.
Churn TMPIMAGE177 probe (07:33:59) -> this probe scan (07:35:26):
`phase-hangsynth127`, `phase-push230` dirs gone vs TMPIMAGE177 census;
`phase-assets170`, `phase-health167`, `phase-push231`, `phase-status139` dirs new at census snapshot vs TMPIMAGE177 census;
guard trio + ipa + muperfect unchanged;
ASSETS170 audit ABSENT at lane-start read, PRESENT at pre-probe check and at probe (22714 B, logs 3, scratch PRESENT) and at endprobe (same; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:35:26 -> 07:35:26: dir list unchanged (30 -> 30 excl. own, listdir only, no new/gone);
sibling snapshots probe vs endprobe identical for all (audit/size/logs/scratch identical).

Disk watch: census-live DF_FREE_LIVE 7765405696 at probe
(census log). TMPIMAGE177 probe token 7772409856, TMPIMAGE176 probe token 7776866304, TMPIMAGE175 probe token 7779987456, TMPIMAGE174 probe token 7786213376, TMPIMAGE173 probe token 7791624192, TMPIMAGE172 probe token 7800160256, TMPIMAGE171 probe token 7805325312, TMPIMAGE170 probe token 7810498560, TMPIMAGE169 probe token 7817240576, TMPIMAGE168 probe token 7826722816, TMPIMAGE167 probe token 7827406848, TMPIMAGE166 probe token 7837749248, TMPIMAGE165 probe token 7844392960, TMPIMAGE164 probe token 7852814336, TMPIMAGE163 probe token 7866617856, TMPIMAGE162 probe token 7867883520, ASSETS166 start token 7790510080, ASSETS166 end token 7790473216, ASSETS167 start token 7784042496, ASSETS167 end token 7783985152, ASSETS168 start token 7778562048, ASSETS168 end token 7778308096, ASSETS169 start token 7774556160, ASSETS169 end token 7778258944 carried here in arithmetic.
Arithmetic: 7765405696-7772409856=-7004160
Arithmetic: 7765405696-7776866304=-11460608
Arithmetic: 7765405696-7779987456=-14581760
Arithmetic: 7765405696-7786213376=-20807680
Arithmetic: 7765405696-7791624192=-26218496
Arithmetic: 7765405696-7800160256=-34754560
Arithmetic: 7765405696-7805325312=-39919616
Arithmetic: 7765405696-7810498560=-45092864
Arithmetic: 7765405696-7817240576=-51834880
Arithmetic: 7765405696-7826722816=-61317120
Arithmetic: 7765405696-7827406848=-62001152
Arithmetic: 7765405696-7837749248=-72343552
Arithmetic: 7765405696-7844392960=-78987264
Arithmetic: 7765405696-7852814336=-87408640
Arithmetic: 7765405696-7866617856=-101212160
Arithmetic: 7765405696-7867883520=-102477824
Arithmetic: 7765405696-7790510080=-25104384
Arithmetic: 7765405696-7790473216=-25067520
Arithmetic: 7765405696-7784042496=-18636800
Arithmetic: 7765405696-7783985152=-18579456
Arithmetic: 7765405696-7778562048=-13156352
Arithmetic: 7765405696-7778308096=-12902400
Arithmetic: 7765405696-7774556160=-9150464
Arithmetic: 7765405696-7778258944=-12853248
Live free vs TMPIMAGE177 probe by -7004160 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7765405696 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7622013
- NONZERO_TOTAL_BYTES_DU 1366769037
- ALL_PHASE_DU_TOTAL 1367091868
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7765405696

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-177 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage178` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status139/release147/hangsynth128/health167/assets170/pitgate27/push231 + own — status139/health167/assets170/push231 present, release147/hangsynth128/pitgate27 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa; phase-status139 briefed ACTIVE nonzero present, supersedes status138 gone vs TMPIMAGE177-era; phase-release147 briefed ACTIVE but no dir at snapshot (audit PRESENT 27835); phase-hangsynth128 briefed ACTIVE but no dir at snapshot (audit ABSENT, logs 0; hangsynth127 gone vs TMPIMAGE177); phase-health167 briefed ACTIVE zero present; phase-assets170 briefed ACTIVE nonzero present; phase-pitgate27 briefed ACTIVE but no dir at snapshot (audit ABSENT, logs 0); phase-push231 briefed ACTIVE zero present, supersedes push230 gone vs TMPIMAGE177).

## Delta vs TMPIMAGE177

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE177:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE177 census scan: `phase-hangsynth127`, `phase-push230`.
New at census snapshot scan: `phase-assets170`, `phase-health167`, `phase-push231`, `phase-status139`.
Changed continuing: none else (guard/ipa/muperfect unchanged; remaining continuing dirs zero unchanged); hangsynth127 gone (superseded by hangsynth128 briefed, no dir), push230 gone (superseded by push231), assets170 new nonzero ACTIVE, health167 new zero ACTIVE, push231 new zero ACTIVE, status139 new nonzero ACTIVE.
Phase dirs excl. own 28 -> 30 (+2; +4 new (assets170/health167/push231/status139) -2 gone (hangsynth127/push230) = +2; scan snapshot 30, endprobe 30).
Depth≤2 nonzero total 7687313 -> 7622013 (-65300; gone nonzero -72173 (phase-push230 72173),
new nonzero +6873 (phase-assets170 2601 + phase-status139 4272),
changed continuing +0,
new zero +2 dirs (phase-health167/phase-push231),
gone zero -1 dir (phase-hangsynth127) counted in zero delta below,
guard/ipa/muperfect delta 0,
net -65300).
Arithmetic: 7622013-7687313=-65300
Arithmetic: 1366769037-1366834337=-65300
Arithmetic: 1367091868-1367157168=-65300
Arithmetic: 30-28=2
Arithmetic: 6-5=1
Arithmetic: 24-23=1
Arithmetic: 7687313-65300=7622013
Arithmetic: 1366834337-65300=1366769037
Arithmetic: 1367157168-65300=1367091868
Arithmetic: 2601+4272=6873
Arithmetic: -72173+6873=-65300
Arithmetic: 1668659+11997+117808+5816676+2601+4272=7622013
Arithmetic: 929689528+430722241+117808+6232587+2601+4272=1366769037
Arithmetic: 1366769037+322831=1367091868
DU nonzero total 1366834337 -> 1366769037 (-65300). All-phase du
total 1367157168 -> 1367091868 (-65300). Zero count 23 -> 24
(depth≤2; gone zero hangsynth127, gone nonzero push230, new nonzero assets170/status139, new zero health167/push231).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS170 audit ABSENT at lane-start read, PRESENT at probe and endprobe, scratch PRESENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:35:26. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.322h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.390h) |
| tmp/phase-assets170 | 2601 | 2601 | 1 | 2026-12-12T07:34:09+02:00 | 2026-12-12T07:34:09+02:00 | ACTIVE briefed (<24h, 0.021h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.691h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.939h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.627h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.357h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.853h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.597h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.597h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.596h) |
| tmp/phase-health167 | 0 | 0 | 0 | 2026-12-12T07:34:56+02:00 | 2026-12-12T07:34:56+02:00 | ZERO ACTIVE briefed (<24h, 0.008h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.596h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.878h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.590h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.591h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.590h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.857h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.243h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.141h) |
| tmp/phase-push231 | 0 | 0 | 0 | 2026-12-12T07:35:23+02:00 | 2026-12-12T07:35:23+02:00 | ZERO ACTIVE briefed (<24h, 0.001h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.542h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.542h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.541h) |
| tmp/phase-status139 | 4272 | 4272 | 1 | 2026-12-12T07:34:06+02:00 | 2026-12-12T07:34:06+02:00 | ACTIVE briefed (<24h, 0.022h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.541h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.754h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.141h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.241h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.551h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release147 tmp/phase-hangsynth128 tmp/phase-pitgate27 no dir at snapshot scan.
Endprobe churn: +0 30 -> 30 excl. own (listdir only, no new/gone); sibling snapshots identical probe vs endprobe.
ASSETS170 sibling audit ABSENT at lane-start read, PRESENT at probe and at endprobe (22714 B, logs 3, scratch PRESENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
4 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7622013 B; nonzero `du -sb` total
1366769037 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367091868 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.500h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.878h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.643h old); touch newest 2026-12-11T19:50:13+02:00 (11.754h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:35:26+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE177/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:35:26+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE177 tokens
(untouched vs TMPIMAGE177); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.853 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.357 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.857 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:35:26+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.853h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.357h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.857h remaining). Live depth≤2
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
status139/release147/hangsynth128/health167/assets170/pitgate27/push231/tmpimage178 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE177 hours 12.877/14.381/12.881 at
its probe, TMPIMAGE176 hours 12.907/14.411/12.911, TMPIMAGE175 hours 12.931/14.435/12.934, TMPIMAGE174 hours 12.956/14.460/12.960, TMPIMAGE173 hours 12.984/14.488/12.987, TMPIMAGE172 hours 13.021/14.525/13.025 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage178.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7622013,
NONZERO_TOTAL_BYTES_DU 1366769037, ALL_PHASE_DU_TOTAL 1367091868,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.853/14.357/12.857,
prior 12.877/14.381/12.881,
prior 12.907/14.411/12.911,
prior 12.931/14.435/12.934,
prior 12.956/14.460/12.960,
prior 12.984/14.488/12.987,
prior 13.021/14.525/13.025,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status139
tmp/phase-release147 tmp/phase-hangsynth128
tmp/phase-health167 tmp/phase-assets170
tmp/phase-pitgate27 tmp/phase-push231
tmp/phase-tmpimage178
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7622013-7687313=-65300,
1366769037-1366834337=-65300, 1367091868-1367157168=-65300,
30-28=2, 6-5=1, 24-23=1,
7765405696, 7772409856, 7776866304, 7779987456, 7786213376, 7791624192, 7800160256,
-65300, -7004160,
12.500, 11.878, 11.754, 9.643,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage178-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage178/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage178-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage178-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage178-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage178-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage178.py`,
`logs/phase-tmpimage178-*.log`.
