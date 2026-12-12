# TMPIMAGE182 audit — `tmp/phase-*` census #182 (REPORT ONLY)

Lane TMPIMAGE182. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage182/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage182-*.log`.
Harness: `scripts/test-tmpimage182.py`.

Sources read: `TMPIMAGE181-AUDIT.md` (33 dirs excl. own, 6 nonzero
7628416 B depth≤2 / 1366775440 B du, 27 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 12.758h /
drivers2 14.262h / pack10 12.762h remaining then at
2026-12-12T07:41:09+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS174-AUDIT.md` sibling
snapshot-or-absent (ABSENT at lane-start read attempt,
ABSENT at probe and at endprobe this lane, logs 2, scratch PRESENT;
see below).
Primary evidence: `logs/phase-tmpimage182-census.log` (probe
2026-12-12T07:42:49+02:00, cutoff 2026-12-11T07:42:49+02:00;
end listdir re-check in same log 2026-12-12T07:42:50+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status141 audit PRESENT 51140 logs 4 scratch ABSENT;
release150 audit PRESENT 27663 logs 6 scratch ABSENT;
hangsynth129 audit ABSENT logs 6 scratch ABSENT;
health169 audit ABSENT logs 16 scratch PRESENT;
assets174 audit ABSENT logs 2 scratch PRESENT;
stockready33 audit PRESENT 11161 logs 0 scratch ABSENT;
push233 audit PRESENT 4386 logs 3 scratch ABSENT;
tmpimage182 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status141 phase-release150 phase-hangsynth129 phase-health169 phase-assets174 phase-stockready33 phase-push233 phase-tmpimage182.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
2 of 7 briefed slots excl. own (assets174/health169 present; hangsynth129/push233/release150/status141/stockready33 no dir at snapshot).
Own `phase-tmpimage182` excluded from counts.
Churn TMPIMAGE181 probe (07:41:09) -> this probe scan (07:42:49):
`phase-assets173`, `phase-hangsynth129`, `phase-phoneready30`, `phase-push233`, `phase-release150`, `phase-shafix83`, `phase-status141` dirs gone vs TMPIMAGE181 census;
`phase-assets174`, `phase-health169`, `phase-release151` dirs new at census snapshot vs TMPIMAGE181 census;
guard trio + ipa + muperfect unchanged;
ASSETS174 audit ABSENT at lane-start read, at probe (logs 2, scratch PRESENT) and at endprobe (same; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:42:49 -> 07:42:50: dir list unchanged (29 -> 29 excl. own, listdir only, no new/gone);
sibling snapshots probe vs endprobe differ only health169 audit ABSENT -> PRESENT 19570 (logs 16, scratch PRESENT both); all other siblings identical.

Disk watch: census-live DF_FREE_LIVE 7739711488 at probe
(census log). TMPIMAGE181 probe token 7757783040, TMPIMAGE180 probe token 7763193856, TMPIMAGE179 probe token 7766089728, TMPIMAGE178 probe token 7765405696, TMPIMAGE177 probe token 7772409856, TMPIMAGE176 probe token 7776866304, TMPIMAGE175 probe token 7779987456, TMPIMAGE174 probe token 7786213376, TMPIMAGE173 probe token 7791624192, TMPIMAGE172 probe token 7800160256, TMPIMAGE171 probe token 7805325312, TMPIMAGE170 probe token 7810498560, TMPIMAGE169 probe token 7817240576, TMPIMAGE168 probe token 7826722816, TMPIMAGE167 probe token 7827406848, TMPIMAGE166 probe token 7837749248, TMPIMAGE165 probe token 7844392960, TMPIMAGE164 probe token 7852814336, TMPIMAGE163 probe token 7866617856, TMPIMAGE162 probe token 7867883520 carried here in arithmetic.
Arithmetic: 7739711488-7757783040=-18071552
Arithmetic: 7739711488-7763193856=-23482368
Arithmetic: 7739711488-7766089728=-26378240
Live free vs TMPIMAGE181 probe by -18071552 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7739711488 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7621472
- NONZERO_TOTAL_BYTES_DU 1366768496
- ALL_PHASE_DU_TOTAL 1367091327
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7739711488

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-181 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage182` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status141/release150/hangsynth129/health169/assets174/stockready33/push233 + own — assets174/health169 present, hangsynth129/push233/release150/status141/stockready33 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa; phase-release151 not briefed, <24h ACTIVE-UNKNOWN).

## Delta vs TMPIMAGE181

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE181:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE181 census scan: `phase-assets173`, `phase-hangsynth129`, `phase-phoneready30`, `phase-push233`, `phase-release150`, `phase-shafix83`, `phase-status141`.
New at census snapshot scan: `phase-assets174`, `phase-health169`, `phase-release151`.
Changed continuing: none (guard/ipa/muperfect and all continuing zero dirs unchanged at depth≤2/du).
Phase dirs excl. own 33 -> 29 (-4; +3 new (assets174, health169, release151) -7 gone (assets173, hangsynth129, phoneready30, push233, release150, shafix83, status141) = -4; scan snapshot 29, endprobe 29).
Depth≤2 nonzero total 7628416 -> 7621472 (-6944; gone nonzero -13276 (phase-assets173 3088, phase-push233 10188),
new nonzero +6332 (3164 (phase-assets174), 3168 (phase-health169)),
changed continuing +0,
new zero +1 dir (phase-release151),
gone zero -5 dirs (phase-hangsynth129, phase-phoneready30, phase-release150, phase-shafix83, phase-status141) counted in zero delta below,
guard/ipa/muperfect delta 0,
net -6944).
Arithmetic: 7621472-7628416=-6944
Arithmetic: 1366768496-1366775440=-6944
Arithmetic: 1367091327-1367098271=-6944
Arithmetic: 29-33=-4
Arithmetic: 6-6=0
Arithmetic: 23-27=-4
Arithmetic: 7621472+6944=7628416
Arithmetic: 1366768496+6944=1366775440
Arithmetic: 1367091327+6944=1367098271
Arithmetic: 3088+10188=13276
Arithmetic: 3164+3168=6332
Arithmetic: -13276+6332=-6944
Arithmetic: 1668659+11997+5816676+117808+3164+3168=7621472
Arithmetic: 929689528+430722241+6232587+117808+3164+3168=1366768496
Arithmetic: 1366768496+322831=1367091327
DU nonzero total 1366775440 -> 1366768496 (-6944). All-phase du
total 1367098271 -> 1367091327 (-6944). Zero count 27 -> 23
(depth≤2; gone zero hangsynth129/phoneready30/release150/shafix83/status141, gone nonzero assets173/push233, new nonzero assets174/health169, new zero release151).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS174 audit ABSENT at lane-start read, at probe and at endprobe, scratch PRESENT at both probe snapshots; snapshot values above govern. HEALTH169 audit flipped ABSENT (probe) -> PRESENT 19570 (endprobe) during census second; snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:42:49. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.445h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.513h) |
| tmp/phase-assets174 | 3164 | 3164 | 1 | 2026-12-12T07:42:13+02:00 | 2026-12-12T07:42:13+02:00 | ACTIVE briefed (<24h, 0.010h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.814h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.062h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.751h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.234h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.730h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.720h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.720h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.719h) |
| tmp/phase-health169 | 3168 | 3168 | 1 | 2026-12-12T07:42:02+02:00 | 2026-12-12T07:42:02+02:00 | ACTIVE briefed (<24h, 0.013h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.719h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.001h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.713h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.714h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.713h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.734h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.366h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.264h) |
| tmp/phase-release151 | 0 | 0 | 0 | 2026-12-12T07:42:15+02:00 | 2026-12-12T07:42:15+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.009h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.665h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.665h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.664h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.664h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.877h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.264h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.364h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.674h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth129 tmp/phase-push233 tmp/phase-release150 tmp/phase-status141 tmp/phase-stockready33 no dir at snapshot scan.
Endprobe churn: +0 29 -> 29 excl. own (listdir only, no new/gone); sibling snapshots differ only health169 audit ABSENT -> PRESENT 19570 probe vs endprobe.
ASSETS174 sibling audit ABSENT at lane-start read, at probe and at endprobe (logs 2, scratch PRESENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
2 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7621472 B; nonzero `du -sb` total
1366768496 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367091327 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.623h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.001h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.766h old); touch newest 2026-12-11T19:50:13+02:00 (11.877h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:42:49+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE181/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:42:49+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE181 tokens
(untouched vs TMPIMAGE181); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.730 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.234 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.734 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:42:49+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.730h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.234h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.734h remaining). Live depth≤2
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
status141/release150/hangsynth129/health169/assets174/stockready33/push233/tmpimage182 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
checkfix 20:39:06, winhostspec 21:20:57, drivers2 guard 21:56:52) —
re-census then. Prior TMPIMAGE181 hours 12.758/14.262/12.762 at its probe, TMPIMAGE180 hours 12.791/14.295/12.795, TMPIMAGE179 hours 12.825/14.329/12.829 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage182.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7621472,
NONZERO_TOTAL_BYTES_DU 1366768496, ALL_PHASE_DU_TOTAL 1367091327,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.730/14.234/12.734,
prior 12.758/14.262/12.762,
prior 12.791/14.295/12.795,
prior 12.825/14.329/12.829,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status141
tmp/phase-release150 tmp/phase-hangsynth129
tmp/phase-health169 tmp/phase-assets174
tmp/phase-stockready33 tmp/phase-push233
tmp/phase-tmpimage182
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-release151,
tmp/stockxbl/xbl.elf,
delta arithmetic 7621472-7628416=-6944,
1366768496-1366775440=-6944, 1367091327-1367098271=-6944,
29-33=-4, 6-6=0, 23-27=-4,
7739711488, 7757783040, 7763193856, 7766089728,
-6944, -18071552,
12.623, 12.001, 11.877, 9.766,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage182-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage182/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage182-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage182-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage182-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage182-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage182.py`,
`logs/phase-tmpimage182-*.log`.
