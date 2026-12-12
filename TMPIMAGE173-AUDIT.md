# TMPIMAGE173 audit — `tmp/phase-*` census #173 (REPORT ONLY)

Lane TMPIMAGE173. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage173/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage173-*.log`.
Harness: `scripts/test-tmpimage173.py`.

Sources read: `TMPIMAGE172-AUDIT.md` (33 dirs excl. own, 7 nonzero
7657905 B depth≤2 / 1366804929 B du, 26 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 13.021h /
drivers2 14.525h / pack10 13.025h remaining then at
2026-12-12T07:25:21+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS165-AUDIT.md` sibling
snapshot-or-absent (PRESENT at probe and at endprobe
this lane, logs 9, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage173-census.log` (probe
2026-12-12T07:27:36+02:00, cutoff 2026-12-11T07:27:36+02:00;
end listdir re-check in same log 2026-12-12T07:27:37+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status136 audit PRESENT 48360 logs 1 scratch PRESENT;
release144 audit PRESENT 27063 logs 5 scratch ABSENT;
hangsynth125 audit ABSENT logs 1 scratch PRESENT
(root `HANGSYNTH125-AUDIT.md` ABSENT, acpi audit ABSENT);
health164 audit PRESENT 21242 logs 20 scratch ABSENT;
assets165 audit PRESENT 17989 logs 9 scratch ABSENT;
photorec27 audit PRESENT 12762 logs 0 scratch ABSENT;
push227 audit ABSENT logs 1 scratch PRESENT;
tmpimage173 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status136 phase-release144 phase-hangsynth125 phase-health164 phase-assets165 phase-photorec27 phase-push227 phase-tmpimage173.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (status136/hangsynth125/push227 present; release144/health164/assets165/photorec27 no dir at snapshot).
Own `phase-tmpimage173` excluded from counts.
Churn TMPIMAGE172 probe (07:25:21) -> this probe scan (07:27:36):
`phase-assets164`, `phase-devsess29`, `phase-hangsynth124`, `phase-push226`, `phase-release143`, `phase-shafix80` dirs gone vs TMPIMAGE172 census;
`phase-hangsynth125`, `phase-push227` dirs new at census snapshot vs TMPIMAGE172 census;
guard trio + ipa + muperfect unchanged;
ASSETS165 audit PRESENT at probe (logs 9, scratch ABSENT) and at endprobe (same; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:27:36 -> 07:27:37: dir list none (29 -> 29 excl. own, listdir only, no new/gone);
sibling snapshots identical at probe vs endprobe (status136/release144/hangsynth125/health164/assets165/photorec27/push227/tmpimage173 identical audit/scratch/logs).

Disk watch: census-live DF_FREE_LIVE 7791624192 at probe
(census log). TMPIMAGE172 probe token 7800160256, TMPIMAGE171 probe token 7805325312, TMPIMAGE170 probe token 7810498560, TMPIMAGE169 probe token 7817240576, TMPIMAGE168 probe token 7826722816, TMPIMAGE167 probe token 7827406848, TMPIMAGE166 probe token 7837749248, TMPIMAGE165 probe token 7844392960, TMPIMAGE164 probe token 7852814336, TMPIMAGE163 probe token 7866617856, TMPIMAGE162 probe token 7867883520, ASSETS160 start token 7830740992, ASSETS160 end token 7830122496 carried here in arithmetic.
Arithmetic: 7791624192-7800160256=-8536064
Arithmetic: 7791624192-7805325312=-13701120
Arithmetic: 7791624192-7810498560=-18874368
Arithmetic: 7791624192-7817240576=-25616384
Arithmetic: 7791624192-7826722816=-35098624
Arithmetic: 7791624192-7827406848=-35782656
Arithmetic: 7791624192-7837749248=-46125056
Arithmetic: 7791624192-7844392960=-52768768
Arithmetic: 7791624192-7852814336=-61190144
Arithmetic: 7791624192-7866617856=-74993664
Arithmetic: 7791624192-7867883520=-76259328
Arithmetic: 7791624192-7830740992=-39116800
Arithmetic: 7791624192-7830122496=-38498304
Live free vs TMPIMAGE172 probe by -8536064 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7791624192 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7694029
- NONZERO_TOTAL_BYTES_DU 1366841053
- ALL_PHASE_DU_TOTAL 1367163884
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7791624192

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-172 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage173` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status136/release144/hangsynth125/health164/assets165/photorec27/push227 + own — status136/hangsynth125/push227 present, release144/health164/assets165/photorec27 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa; phase-status136 briefed ACTIVE this lane (was ACTIVE-UNKNOWN zero in TMPIMAGE172, now nonzero 42205); phase-release144 briefed ACTIVE but no dir at snapshot, supersedes release143 gone vs TMPIMAGE172; phase-hangsynth125 briefed ACTIVE supersedes hangsynth124 gone vs TMPIMAGE172; phase-health164 briefed ACTIVE but no dir at snapshot; phase-assets165 briefed ACTIVE but no dir at snapshot, supersedes assets164 gone vs TMPIMAGE172; phase-photorec27 briefed ACTIVE but no dir at snapshot; phase-push227 briefed ACTIVE supersedes push226 gone vs TMPIMAGE172).

## Delta vs TMPIMAGE172

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE172:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE172 census scan: `phase-assets164`, `phase-devsess29`, `phase-hangsynth124`, `phase-push226`, `phase-release143`, `phase-shafix80`.
New at census snapshot scan: `phase-hangsynth125`, `phase-push227`.
Changed continuing: `phase-status136` 0 -> 42205 (briefed ACTIVE); none else (guard/ipa/muperfect unchanged; remaining continuing dirs zero unchanged); release143 superseded by release144 (no dir), hangsynth124 superseded by hangsynth125, assets164 superseded by assets165 (no dir), push226 superseded by push227, shafix80/devsess29 gone (no longer in briefed ACTIVE set this lane).
Phase dirs excl. own 33 -> 29 (-4; +2 new -6 gone = -4; scan snapshot 29, endprobe 29).
Depth≤2 nonzero total 7657905 -> 7694029 (+36124; gone nonzero -42765 (phase-assets164 2444 + phase-hangsynth124 32789 + phase-push226 7532),
new nonzero +36684 (phase-hangsynth125 36684),
changed continuing +42205 (phase-status136 42205),
new zero +1 dir (push227),
gone zero +0 dirs counted in zero delta below,
guard/ipa/muperfect delta 0,
net +36124).
Arithmetic: 7694029-7657905=36124
Arithmetic: 1366841053-1366804929=36124
Arithmetic: 1367163884-1367127760=36124
Arithmetic: 29-33=-4
Arithmetic: 6-7=-1
Arithmetic: 23-26=-3
Arithmetic: 7657905+36124=7694029
Arithmetic: 1366804929+36124=1366841053
Arithmetic: 1367127760+36124=1367163884
Arithmetic: 2444+32789+7532=42765
Arithmetic: 36684+42205=78889
Arithmetic: 78889-42765=36124
Arithmetic: 1668659+11997+5816676+117808+36684+42205=7694029
Arithmetic: 929689528+430722241+6232587+117808+36684+42205=1366841053
Arithmetic: 1366841053+322831=1367163884
DU nonzero total 1366804929 -> 1366841053 (+36124). All-phase du
total 1367127760 -> 1367163884 (+36124). Zero count 26 -> 23
(depth≤2; gone zero devsess29/release143/shafix80, gone nonzero assets164/hangsynth124/push226, new nonzero hangsynth125, new zero push227, continuing status136 zero->nonzero).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS165 audit PRESENT at probe and endprobe, scratch ABSENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:27:36. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.191h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.260h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.561h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.808h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.497h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.488h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.984h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.467h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.466h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.465h) |
| tmp/phase-hangsynth125 | 36684 | 36684 | 1 | 2026-12-12T07:26:49+02:00 | 2026-12-12T07:27:33+02:00 | ACTIVE briefed (<24h, 0.001h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.465h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.747h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.460h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.461h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.459h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.987h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.112h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.010h) |
| tmp/phase-push227 | 0 | 0 | 0 | 2026-12-12T07:26:31+02:00 | 2026-12-12T07:26:31+02:00 | ZERO ACTIVE briefed (<24h, 0.018h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.411h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.411h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.411h) |
| tmp/phase-status136 | 42205 | 42205 | 1 | 2026-12-12T07:26:15+02:00 | 2026-12-12T07:26:57+02:00 | ACTIVE briefed (<24h, 0.011h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.410h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.623h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.010h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.111h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.420h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release144 tmp/phase-health164 tmp/phase-assets165 tmp/phase-photorec27 no dir at snapshot scan.
Endprobe churn: none 29 -> 29 excl. own (listdir only); sibling snapshots identical probe vs endprobe.
ASSETS165 sibling audit PRESENT at probe and at endprobe (logs 9, scratch ABSENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7694029 B; nonzero `du -sb` total
1366841053 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367163884 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.369h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.747h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.512h old); touch newest 2026-12-11T19:50:13+02:00 (11.623h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:27:36+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE172/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:27:36+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE172 tokens
(untouched vs TMPIMAGE172); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.984 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.488 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.987 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:27:36+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.984h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.488h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.987h remaining). Live depth≤2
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
status136/release144/hangsynth125/health164/assets165/photorec27/push227/tmpimage173 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE172 hours 13.021/14.525/13.025 at
its probe, TMPIMAGE171 hours 13.042/14.546/13.046, TMPIMAGE170 hours 13.072/14.576/13.076 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage173.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7694029,
NONZERO_TOTAL_BYTES_DU 1366841053, ALL_PHASE_DU_TOTAL 1367163884,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.984/14.488/12.987,
prior 13.021/14.525/13.025,
prior 13.042/14.546/13.046,
prior 13.072/14.576/13.076,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status136
tmp/phase-release144 tmp/phase-hangsynth125
tmp/phase-health164 tmp/phase-assets165
tmp/phase-photorec27 tmp/phase-push227
tmp/phase-assets164 tmp/phase-hangsynth124
tmp/phase-push226 tmp/phase-release143
tmp/phase-tmpimage173
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7694029-7657905=36124,
1366841053-1366804929=36124, 1367163884-1367127760=36124,
29-33=-4, 6-7=-1, 23-26=-3,
7791624192, 7800160256, 7805325312, 7810498560,
36124, -8536064,
12.369, 11.747, 11.623, 9.512,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage173-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage173/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage173-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage173-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage173-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage173-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage173.py`,
`logs/phase-tmpimage173-*.log`.
