# TMPIMAGE314 audit — `tmp/phase-*` census #314 (REPORT ONLY)
Lane TMPIMAGE314. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage314/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage314-*.log`.
Harness: `scripts/test-tmpimage314.py`.
Sources read: `TMPIMAGE313-AUDIT.md` (30 dirs excl. own scan, 7 nonzero
7760768 B depth≤2 / 1366907792 B du, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 6.798h /
drivers2 8.302h / pack10 6.802h remaining then at
2026-12-12T13:38:44+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B),
`ASSETS297-AUDIT.md` sibling snapshot-or-absent: PRESENT at pre-census check (30477 B) and at probe below (30477 B, logs 10, scratch False).
Primary evidence: `logs/phase-tmpimage314-census.log` (probe
  2026-12-12T13:41:56+02:00, cutoff 2026-12-11T13:41:56+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status221 audit PRESENT 66300 logs 7 scratch False;
release276 audit ABSENT logs 0 scratch False;
hangsynth210 audit ABSENT logs 0 scratch True;
health283 audit PRESENT 24079 logs 20 scratch False;
assets297 audit PRESENT 30477 logs 10 scratch False;
devsess57 audit ABSENT logs 2 scratch True;
push321 audit PRESENT 4509 logs 8 scratch False;
tmpimage314 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-assets297 phase-devsess57 phase-hangsynth210 phase-health283 phase-push321 phase-release276 phase-status221 phase-tmpimage314.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
2 of 7 briefed slots excl. own (phase-devsess57, phase-hangsynth210 present; phase-assets297, phase-health283, phase-push321, phase-release276, phase-status221 no dir at snapshot).
Own `phase-tmpimage314` excluded from counts.
Churn TMPIMAGE313 probe (2026-12-12T13:38:44+02:00) -> this probe scan (2026-12-12T13:41:56+02:00):
`phase-devsess57` 0, `phase-hangsynth210` 0 new at census snapshot scan vs TMPIMAGE313 census scan;
`phase-assets296` 25256, `phase-hangsynth209` 120331, `phase-health283` 41, `phase-push321` 0 gone vs TMPIMAGE313 census scan;
no other survivor size changes (guard trio + ipa + muperfect unchanged);
ASSETS297 audit PRESENT at probe (30477 B, logs 10, scratch False); sibling snapshot recorded.
End churn in census log: none (28 -> 28 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 28 -> 28 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6454370304 at probe
 (census log). TMPIMAGE313 probe token 6414970880.
DF_FREE_END 6454329344 at census end.
Arithmetic: 7760768-7615140=145628
Arithmetic: 1366907792-1366762164=145628
Arithmetic: 1367230623-1367084995=145628
Arithmetic: 30-28=2
Arithmetic: 28-30=-2
Arithmetic: 7-4=3
Arithmetic: 24-23=1
Arithmetic: 23-24=-1
Arithmetic: 25256+120331+41=145628
Arithmetic: 7760768-145628=7615140
Arithmetic: 1366907792-145628=1366762164
Arithmetic: 1367230623-145628=1367084995
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 4+24=28
Arithmetic: 7+23=30
Arithmetic: 7615140-7497332=117808
Arithmetic: 1366762164-1366644356=117808
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6454370304-6414970880=39399424
Arithmetic: 6454329344-6454370304=-40960
Arithmetic: 6454329344-6414991360=39337984
Arithmetic: 6454329344-6414970880=39358464
Arithmetic: 6.798-6.745=0.053
Arithmetic: 8.302-8.249=0.053
Arithmetic: 6.802-6.748=0.054
Arithmetic: 25256-0=25256
Arithmetic: 120331-0=120331
Arithmetic: 41-0=41
Arithmetic: 5747-0=5747
Live free vs TMPIMAGE313 probe by 39399424 B; DF volatile (-40960 B live->end in census seconds, sibling activity, no
per-lane attribution), re-measure live before any build. Notable:
6454370304 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7615140
- NONZERO_TOTAL_BYTES_DU 1366762164
- ALL_PHASE_DU_TOTAL 1367084995
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6454370304
- DF_FREE_END 6454329344

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-313 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2, `phase-devsess57` and `phase-hangsynth210` briefed-active zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage314` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status221/release276/hangsynth210/health283/assets297/devsess57/push321 + own — tmp/phase-status221 tmp/phase-release276 tmp/phase-hangsynth210 tmp/phase-health283 tmp/phase-assets297 tmp/phase-devsess57 tmp/phase-push321 tmp/phase-tmpimage314 — 2 of 7 briefed present at snapshot scan: phase-devsess57, phase-hangsynth210);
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

Derived ACTIVE live at probe: status221 audit PRESENT 66300 logs 7 scratch False; release276 audit ABSENT logs 0 scratch False; hangsynth210 audit ABSENT logs 0 scratch True; health283 audit PRESENT 24079 logs 20 scratch False; assets297 audit PRESENT 30477 logs 10 scratch False; devsess57 audit ABSENT logs 2 scratch True; push321 audit PRESENT 4509 logs 8 scratch False; tmpimage314 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE313

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE313:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 2026-12-11T23:00:03+02:00. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-devsess57` (0 zero), `phase-hangsynth210` (0 zero). Gone vs TMPIMAGE313 census scan: `phase-assets296` (25256 nonzero), `phase-hangsynth209` (120331 nonzero), `phase-health283` (41 nonzero), `phase-push321` (0 zero). No other survivor changes.
Phase dirs excl. own 30 -> 28 (-2; +2 new -4 gone = -2; scan snapshot 28, census end 28).
Depth≤2 nonzero total 7760768 -> 7615140 (-145628; new nonzero dirs 0, survivor change 0, gone nonzero dirs 145628, net nonzero 4 (7 -> 4), net zero 24 (23 -> 24), guard/ipa/muperfect delta 0).
DU nonzero total 1366907792 -> 1366762164 (-145628). All-phase du
total 1367230623 -> 1367084995 (-145628). Zero count 23 -> 24
(depth≤2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS297 audit PRESENT at probe (30477 B, logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE313 audit PRESENT (see prior census). status221 audit PRESENT 66300 logs 7 scratch False; release276 audit ABSENT logs 0 scratch False; hangsynth210 audit ABSENT logs 0 scratch True; health283 audit PRESENT 24079 logs 20 scratch False; assets297 audit PRESENT 30477 logs 10 scratch False; devsess57 audit ABSENT logs 2 scratch True; push321 audit PRESENT 4509 logs 8 scratch False; tmpimage314 audit ABSENT logs 1 scratch True.
Endprobe churn 0 (28 -> 28).
Briefed-ACTIVE absent dirs at scan: tmp/phase-assets297, tmp/phase-health283, tmp/phase-push321, tmp/phase-release276, tmp/phase-status221 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-devsess57, tmp/phase-hangsynth210.
Briefed set change vs TMPIMAGE313: release276 replaces release275, hangsynth210 replaces hangsynth209, assets297 replaces assets296, devsess57 replaces pitgate54, tmpimage314 replaces tmpimage313; status221, health283, push321 unchanged.
Guard trio fd10/drivers2/pack10 remaining then 6.798/8.302/6.802 at TMPIMAGE313 probe -> now 6.745/8.249/6.748 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T13:41:56+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.430h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.499h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.800h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 17.047h) |
| tmp/phase-devsess57 | 0 | 0 | 0 | 2026-12-12T13:41:08+02:00 | 2026-12-12T13:41:08+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.013h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.736h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 8.249h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 6.745h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.706h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.705h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.704h) |
| tmp/phase-hangsynth210 | 0 | 0 | 0 | 2026-12-12T13:41:56+02:00 | 2026-12-12T13:41:56+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.000h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.704h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 17.986h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.698h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.700h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 14.698h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 6.748h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.351h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.249h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.650h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.650h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.650h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.649h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 17.862h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.249h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.350h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.659h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-assets297, tmp/phase-health283, tmp/phase-push321, tmp/phase-release276, tmp/phase-status221 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-devsess57, tmp/phase-hangsynth210.
Endprobe churn: scan 28 -> census end 28 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS297 sibling audit PRESENT at probe (30477 B, logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
2 of 7 briefed slots excl. own at snapshot scan; census end 28 excl. own).
Nonzero depth≤2 total 7615140 B; nonzero `du -sb` total
1366762164 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367084995 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (18.608h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (17.986h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(15.751h old); touch newest 2026-12-11T19:50:13+02:00 (17.862h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T13:41:56+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE313/TMPIMAGE312/TMPRECLAIM1, re-timed live
at probe 2026-12-12T13:41:56+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE313 tokens
(untouched vs TMPIMAGE313); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 6.745 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 8.249 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 6.748 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T13:41:56+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 6.745h remaining),
2026-12-12T21:56:52+02:00 (drivers2, 8.249h remaining),
2026-12-12T20:26:51+02:00 (pack10, 6.748h remaining).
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
status221/release276/hangsynth210/health283/assets297/devsess57/push321/tmpimage314 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE313 hours 6.798/8.302/6.802 at its probe, TMPIMAGE312 hours 6.849/8.353/6.853 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage314.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7615140,
NONZERO_TOTAL_BYTES_DU 1366762164, ALL_PHASE_DU_TOTAL 1367084995,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 6.745/8.249/6.748,
prior 6.798/8.302/6.802,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status221
tmp/phase-release276 tmp/phase-hangsynth210
tmp/phase-health283 tmp/phase-assets297
tmp/phase-devsess57 tmp/phase-push321
tmp/phase-tmpimage314
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-hangsynth210
tmp/stockxbl/xbl.elf,
delta arithmetic 7760768-7615140=145628,
delta arithmetic 1366907792-1366762164=145628,
delta arithmetic 1367230623-1367084995=145628,
delta arithmetic 30-28=2,
delta arithmetic 4+24=28,
6454370304, 6414970880,
39399424,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage314-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage314/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage314-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage314-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage314-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage314-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage314.py`,
`logs/phase-tmpimage314-*.log`.
