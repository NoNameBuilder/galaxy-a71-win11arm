# TMPIMAGE188 audit — `tmp/phase-*` census #188 (REPORT ONLY)

Lane TMPIMAGE188. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage188/` (census script, removed
at end, verified absent; project scratch ABSENT at probe and
endprobe snapshots below — own scratch is this census dir itself).
Logs: `logs/phase-tmpimage188-*.log`.
Harness: `scripts/test-tmpimage188.py`.

Sources read: `TMPIMAGE187-AUDIT.md` (29 dirs excl. own, 6 nonzero
7621208 B depth≤2 / 1366768232 B du, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 12.565h /
drivers2 14.069h / pack10 12.569h remaining then at
2026-12-12T07:52:42+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS180-AUDIT.md` sibling
snapshot-or-absent (PRESENT at lane-start read and at probe
19325 B, PRESENT at endprobe, logs 9, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage188-census.log` (probe
2026-12-12T07:54:12+02:00, cutoff 2026-12-11T07:54:12+02:00;
end listdir re-check in same log 2026-12-12T07:54:14+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status146 audit ABSENT logs 0 scratch ABSENT;
release157 audit PRESENT 29806 logs 0 scratch ABSENT;
hangsynth133 audit ABSENT logs 1 scratch PRESENT;
health174 audit PRESENT 21398 logs 20 scratch ABSENT;
assets180 audit PRESENT 19325 logs 9 scratch ABSENT;
stocksess32 audit PRESENT 15777 logs 5 scratch ABSENT;
push238 audit ABSENT logs 1 scratch PRESENT;
tmpimage188 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status146 phase-release157 phase-hangsynth133 phase-health174 phase-assets180 phase-stocksess32 phase-push238 phase-tmpimage188.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
2 of 7 briefed slots excl. own (hangsynth133/push238 present; status146/release157/health174/assets180/stocksess32 no dir at snapshot).
Own `phase-tmpimage188` excluded from counts.
Churn TMPIMAGE187 probe (07:52:42) -> this probe scan (07:54:12):
`phase-release156`, `phase-status145` dirs gone vs TMPIMAGE187 census;
`phase-pitgate29`, `phase-push238` dirs new at census snapshot vs TMPIMAGE187 census;
guard trio + ipa + muperfect + hangsynth133 unchanged;
ASSETS180 audit PRESENT at lane-start read, at probe (19325 B, logs 9, scratch ABSENT) and at endprobe (same; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:54:12 -> 07:54:14: dir list unchanged (29 -> 29 excl. own, listdir only, no new/gone);
sibling snapshots probe vs endprobe identical (SIBLING_IDENTICAL True in census log).

Disk watch: census-live DF_FREE_LIVE 7712190464 at probe
(census log). TMPIMAGE187 probe token 7719309312, TMPIMAGE186 probe token 7721402368, TMPIMAGE185 probe token 7729848320, TMPIMAGE184 probe token 7729963008, TMPIMAGE183 probe token 7738093568, TMPIMAGE182 probe token 7739711488, TMPIMAGE181 probe token 7757783040, TMPIMAGE180 probe token 7763193856 carried here in arithmetic.
Arithmetic: 7712190464-7719309312=-7118848
Arithmetic: 7712190464-7721402368=-9211904
Arithmetic: 7712190464-7729848320=-17657856
Arithmetic: 7712190464-7729963008=-17772544
Arithmetic: 7712190464-7738093568=-25903104
Arithmetic: 7712190464-7739711488=-27521024
Arithmetic: 7712190464-7763193856=-51003392
Arithmetic: 7712190464-7757783040=-45592576
Arithmetic: 7712190464-7719309312=-7118848
Live free vs TMPIMAGE187 probe by -7118848 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7712190464 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7618396
- NONZERO_TOTAL_BYTES_DU 1366765420
- ALL_PHASE_DU_TOTAL 1367088251
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7712190464

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-187 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2, and briefed-ACTIVE zero dirs none present — hangsynth133/push238 nonzero briefed present).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage188` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status146/release157/hangsynth133/health174/assets180/stocksess32/push238 + own — hangsynth133/push238 present, status146/release157/health174/assets180/stocksess32 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-pitgate29).

## Delta vs TMPIMAGE187

Guard trio + `phase-ipa` + `phase-muperfect` + `phase-hangsynth133` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831,
`tmp/phase-hangsynth133` 2107 du 2107 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE187:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE187 census scan: `phase-release156`, `phase-status145`.
New at census snapshot scan: `phase-pitgate29`, `phase-push238`.
Changed continuing: none of the continuing nonzero dirs changed size (guard/ipa/muperfect/hangsynth133 delta 0).
Phase dirs excl. own 29 -> 29 (+0; +2 new (pitgate29, push238) -2 gone (release156, status145) = 0; scan snapshot 29, endprobe 29).
Depth≤2 nonzero total 7621208 -> 7618396 (-2812; gone nonzero -3961 (phase-status145 3961),
new nonzero +1149 (1149 (phase-push238)),
new zero +1 dir (phase-pitgate29),
changed continuing +0,
gone zero -1 dir (phase-release156),
guard/ipa/muperfect/hangsynth133 delta 0,
net -2812).
Arithmetic: 7618396-7621208=-2812
Arithmetic: 1366765420-1366768232=-2812
Arithmetic: 1367088251-1367091063=-2812
Arithmetic: 29-29=0
Arithmetic: 6-6=0
Arithmetic: 23-23=0
Arithmetic: 7618396+2812=7621208
Arithmetic: 1149-3961=-2812
Arithmetic: -3961+1149=-2812
Arithmetic: 1668659+11997+5816676+117808+2107+1149=7618396
Arithmetic: 929689528+430722241+6232587+117808+2107+1149=1366765420
Arithmetic: 1366765420+322831=1367088251
DU nonzero total 1366768232 -> 1366765420 (-2812). All-phase du
total 1367091063 -> 1367088251 (-2812). Zero count 23 -> 23
(depth≤2; gone zero release156, gone nonzero status145, new nonzero push238, new zero pitgate29).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS180 audit PRESENT at lane-start read, at probe and at endprobe, scratch ABSENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:54:12. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.635h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.703h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.004h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.252h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.940h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.044h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.540h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.910h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.910h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.909h) |
| tmp/phase-hangsynth133 | 2107 | 2107 | 1 | 2026-12-12T07:52:42+02:00 | 2026-12-12T07:52:42+02:00 | ACTIVE briefed (<24h, 0.025h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.909h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.190h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.903h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.904h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.903h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.544h remaining) |
| tmp/phase-pitgate29 | 0 | 0 | 0 | 2026-12-12T07:54:12+02:00 | 2026-12-12T07:54:12+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.000h) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.556h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.454h) |
| tmp/phase-push238 | 1149 | 1149 | 1 | 2026-12-12T07:53:12+02:00 | 2026-12-12T07:53:12+02:00 | ACTIVE briefed (<24h, 0.017h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.855h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.855h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.854h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.854h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.067h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.454h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.554h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.864h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status146 tmp/phase-release157 tmp/phase-health174 tmp/phase-assets180 tmp/phase-stocksess32 no dir at snapshot scan.
Endprobe churn: +0 29 -> 29 excl. own (listdir only, no new/gone); sibling snapshots probe vs endprobe identical.
ASSETS180 sibling audit PRESENT at lane-start read, at probe and at endprobe (19325 B, logs 9, scratch ABSENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
2 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7618396 B; nonzero `du -sb` total
1366765420 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367088251 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.813h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.190h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.956h old); touch newest 2026-12-11T19:50:13+02:00 (12.067h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:54:12+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE187/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:54:12+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE187 tokens
(untouched vs TMPIMAGE187); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.540 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.044 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.544 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:54:12+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.540h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.044h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.544h remaining). Live depth≤2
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
status146/release157/hangsynth133/health174/assets180/stocksess32/push238/tmpimage188 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE187 hours 12.565/14.069/12.569 at its probe, TMPIMAGE186 hours 12.606/14.110/12.610, TMPIMAGE185 hours 12.631/14.135/12.635, TMPIMAGE184 hours 12.668/14.172/12.672, TMPIMAGE183 hours 12.696/14.200/12.700 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage188.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7618396,
NONZERO_TOTAL_BYTES_DU 1366765420, ALL_PHASE_DU_TOTAL 1367088251,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.540/14.044/12.544,
prior 12.565/14.069/12.569,
prior 12.606/14.110/12.610,
prior 12.631/14.135/12.635,
prior 12.668/14.172/12.672,
prior 12.696/14.200/12.700,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status146
tmp/phase-release157 tmp/phase-hangsynth133
tmp/phase-health174 tmp/phase-assets180
tmp/phase-stocksess32 tmp/phase-push238
tmp/phase-tmpimage188
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-pitgate29 tmp/phase-push238
tmp/phase-release156 tmp/phase-status145
tmp/phase-hangsynth133 tmp/phase-status144
tmp/stockxbl/xbl.elf,
delta arithmetic 7618396-7621208=-2812,
1366765420-1366768232=-2812, 1367088251-1367091063=-2812,
29-29=0, 6-6=0, 23-23=0,
7712190464, 7719309312, 7721402368, 7729848320, 7729963008, 7738093568, 7739711488, 7757783040, 7763193856,
-2812, -7118848,
12.813, 12.190, 12.067, 9.956,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage188-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage188/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage188-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage188-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage188-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage188-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage188.py`,
`logs/phase-tmpimage188-*.log`.
