# TMPIMAGE312 audit — `tmp/phase-*` census #312 (REPORT ONLY)
Lane TMPIMAGE312. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage312/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage312-*.log`.
Harness: `scripts/test-tmpimage312.py`.
Sources read: `TMPIMAGE311-AUDIT.md` (29 dirs excl. own scan, 6 nonzero
7673178 B depth≤2 / 1366820202 B du, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 6.925h /
drivers2 8.430h / pack10 6.929h remaining then at
2026-12-12T13:31:05+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B),
`ASSETS295-AUDIT.md` sibling snapshot-or-absent: PRESENT at probe below (28505 B, logs 10, scratch False).
Primary evidence: `logs/phase-tmpimage312-census.log` (probe
  2026-12-12T13:35:40+02:00, cutoff 2026-12-11T13:35:40+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status220 audit PRESENT 62537 logs 2 scratch True;
release274 audit PRESENT 31032 logs 5 scratch False;
hangsynth208 audit ABSENT logs 6 scratch False;
shafix107 audit PRESENT 4445 logs 3 scratch True;
assets295 audit PRESENT 28505 logs 10 scratch False;
stocksess58 audit PRESENT 15696 logs 6 scratch False;
push320 audit PRESENT 4569 logs 8 scratch False;
tmpimage312 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status220 phase-release274 phase-hangsynth208 phase-shafix107 phase-assets295 phase-stocksess58 phase-push320 phase-tmpimage312.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
2 of 7 briefed slots excl. own (phase-status220, phase-shafix107 present; phase-release274, phase-hangsynth208, phase-assets295, phase-stocksess58, phase-push320 no dir at snapshot).
Own `phase-tmpimage312` excluded from counts.
Churn TMPIMAGE311 probe (2026-12-12T13:31:05+02:00) -> this probe scan (2026-12-12T13:35:40+02:00):
`phase-shafix107` 0, `phase-status220` 5747 new at census snapshot scan vs TMPIMAGE311 census scan;
`phase-assets295` 2841, `phase-hangsynth208` 55197, `phase-push320` 0 gone vs TMPIMAGE311 census scan;
no other survivor size changes (guard trio + ipa + muperfect unchanged);
ASSETS295 audit PRESENT at probe (28505 B, logs 10, scratch False); sibling snapshot recorded.
End churn in census log: none (28 -> 28 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 28 -> 28 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6437011456 at probe
 (census log). TMPIMAGE311 probe token 6471856128.
DF_FREE_END 6437072896 at census end.
Arithmetic: 7620887-7673178=-52291
Arithmetic: 1366767911-1366820202=-52291
Arithmetic: 1367090742-1367143033=-52291
Arithmetic: 28-29=-1
Arithmetic: 5-6=-1
Arithmetic: 23-23=0
Arithmetic: 2841+55197=58038
Arithmetic: 5747-58038=-52291
Arithmetic: 7673178+5747-58038=7620887
Arithmetic: 11997+1668659+117808+5816676+5747=7620887
Arithmetic: 430722241+929689528+117808+6232587+5747=1366767911
Arithmetic: 1366767911+322831=1367090742
Arithmetic: 23+5=28
Arithmetic: 117808+5747=123555
Arithmetic: 7620887-7497332=123555
Arithmetic: 1366767911-1366644356=123555
Arithmetic: 1366644356+123555=1366767911
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6437011456-6471856128=-34844672
Arithmetic: 6437072896-6437011456=61440
Arithmetic: 6437072896-6471856128=-34783232
Arithmetic: 6437072896-6471520256=-34447360
Arithmetic: 6.925-6.849=0.076
Arithmetic: 8.430-8.353=0.077
Arithmetic: 6.929-6.853=0.076
Arithmetic: 5747-0=5747
Arithmetic: 2841-0=2841
Arithmetic: 55197-0=55197
Live free vs TMPIMAGE311 probe by -34844672 B; DF volatile (61440 B live->end in census seconds, sibling activity, no
per-lane attribution), re-measure live before any build. Notable:
6437011456 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7620887
- NONZERO_TOTAL_BYTES_DU 1366767911
- ALL_PHASE_DU_TOTAL 1367090742
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6437011456
- DF_FREE_END 6437072896

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-311 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2, `phase-shafix107` briefed-active zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage312` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status220/release274/hangsynth208/shafix107/assets295/stocksess58/push320 + own — tmp/phase-status220 tmp/phase-release274 tmp/phase-hangsynth208 tmp/phase-shafix107 tmp/phase-assets295 tmp/phase-stocksess58 tmp/phase-push320 tmp/phase-tmpimage312 — 2 of 7 briefed present at snapshot scan: phase-status220, phase-shafix107);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, present live but not in briefed set).

Derived ACTIVE live at probe: status220 audit PRESENT 62537 logs 2 scratch True; release274 audit PRESENT 31032 logs 5 scratch False; hangsynth208 audit ABSENT logs 6 scratch False; shafix107 audit PRESENT 4445 logs 3 scratch True; assets295 audit PRESENT 28505 logs 10 scratch False; stocksess58 audit PRESENT 15696 logs 6 scratch False; push320 audit PRESENT 4569 logs 8 scratch False; tmpimage312 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE311

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE311:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 2026-12-11T23:00:03+02:00. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-shafix107` (0 zero), `phase-status220` (5747 nonzero). Gone vs TMPIMAGE311 census scan: `phase-assets295` (2841 nonzero), `phase-hangsynth208` (55197 nonzero), `phase-push320` (0 zero). No other survivor changes.
Phase dirs excl. own 29 -> 28 (-1; +2 new -3 gone = -1; scan snapshot 28, census end 28).
Depth≤2 nonzero total 7673178 -> 7620887 (-52291; new nonzero dirs 5747, survivor change 0, gone nonzero dirs 58038, net nonzero 5 (6 -> 5), net zero 23 (23 -> 23), guard/ipa/muperfect delta 0).
DU nonzero total 1366820202 -> 1366767911 (-52291). All-phase du
total 1367143033 -> 1367090742 (-52291). Zero count 23 -> 23
(depth≤2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS295 audit PRESENT at probe (28505 B, logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE311 audit PRESENT (see prior census). status220 audit PRESENT 62537 logs 2 scratch True; release274 audit PRESENT 31032 logs 5 scratch False; hangsynth208 audit ABSENT logs 6 scratch False; shafix107 audit PRESENT 4445 logs 3 scratch True; assets295 audit PRESENT 28505 logs 10 scratch False; stocksess58 audit PRESENT 15696 logs 6 scratch False; push320 audit PRESENT 4569 logs 8 scratch False; tmpimage312 audit ABSENT logs 1 scratch True.
Endprobe churn 0 (28 -> 28).
Briefed-ACTIVE absent dirs at scan: tmp/phase-release274, tmp/phase-hangsynth208, tmp/phase-assets295, tmp/phase-stocksess58, tmp/phase-push320 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status220, tmp/phase-shafix107.
Briefed set change vs TMPIMAGE311: status220 replaces status219, release274 replaces release273, hangsynth208 retained, shafix107 replaces health282, assets295 replaces assets294, stocksess58 replaces stockready59, push320 retained, tmpimage312 replaces tmpimage311.
Guard trio fd10/drivers2/pack10 remaining then 6.925/8.430/6.929 at TMPIMAGE311 probe -> now 6.849/8.353/6.853 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T13:35:40+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.326h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.394h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.695h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.943h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.631h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 8.353h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 6.849h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.601h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.601h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.600h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.600h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 17.881h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.594h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.595h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 14.594h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 6.853h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.247h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.145h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.546h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.546h) |
| tmp/phase-shafix107 | 0 | 0 | 0 | 2026-12-12T13:34:48+02:00 | 2026-12-12T13:34:48+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.015h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.545h) |
| tmp/phase-status220 | 5747 | 5747 | 1 | 2026-12-12T13:33:38+02:00 | 2026-12-12T13:33:38+02:00 | ACTIVE (briefed nonzero <24h, 0.034h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.545h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 17.758h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.145h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.245h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.555h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release274, tmp/phase-hangsynth208, tmp/phase-assets295, tmp/phase-stocksess58, tmp/phase-push320 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status220, tmp/phase-shafix107.
Endprobe churn: scan 28 -> census end 28 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS295 sibling audit PRESENT at probe (28505 B, logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
2 of 7 briefed slots excl. own at snapshot scan; census end 28 excl. own).
Nonzero depth≤2 total 7620887 B; nonzero `du -sb` total
1366767911 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367090742 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (18.504h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (17.881h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(15.647h old); touch newest 2026-12-11T19:50:13+02:00 (17.758h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T13:35:40+02:00. All `du -sb` rc0, no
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
(0 B on either measure
). Nothing deleted this lane.

## Updated reclaim timing spec (no deletion — coordinator decides)

Carried from TMPIMAGE311/TMPIMAGE310/TMPRECLAIM1, re-timed live
at probe 2026-12-12T13:35:40+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE311 tokens
(untouched vs TMPIMAGE311); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 6.849 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 8.353 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 6.853 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T13:35:40+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 6.849h remaining),
2026-12-12T21:56:52+02:00 (drivers2, 8.353h remaining),
2026-12-12T20:26:51+02:00 (pack10, 6.853h remaining).
Live depth≤2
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
status220/release274/hangsynth208/shafix107/assets295/stocksess58/push320/tmpimage312 unless superseded explicitly); G4 path ≠ tmp/stockxbl
and tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.
Token: reclaim-after-crossings+G1..G6

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(ipa 2026-12-12T19:42:46+02:00, touch 2026-12-12T19:50:13+02:00, then fd10 guard 2026-12-12T20:26:37+02:00,
pack10 guard 2026-12-12T20:26:51+02:00, checkfix 2026-12-12T20:39:06+02:00, winhostspec 2026-12-12T21:20:57+02:00, drivers2 guard 2026-12-12T21:56:52+02:00) —
re-census then. Prior TMPIMAGE311 hours 6.925/8.430/6.929 at its probe, TMPIMAGE310 hours 7.007/8.512/7.011 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage312.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7620887,
NONZERO_TOTAL_BYTES_DU 1366767911, ALL_PHASE_DU_TOTAL 1367090742,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 6.849/8.353/6.853,
prior 6.925/8.430/6.929,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status220
tmp/phase-release274 tmp/phase-hangsynth208
tmp/phase-shafix107 tmp/phase-assets295
tmp/phase-stocksess58 tmp/phase-push320
tmp/phase-tmpimage312
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-shafix107
tmp/stockxbl/xbl.elf,
delta arithmetic 7620887-7673178=-52291,
delta arithmetic 1366767911-1366820202=-52291,
delta arithmetic 1367090742-1367143033=-52291,
delta arithmetic 28-29=-1,
delta arithmetic 23+5=28,
6437011456, 6471856128,
-34844672,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage312-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage312/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage312-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage312-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage312-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage312-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage312.py`,
`logs/phase-tmpimage312-*.log`.
