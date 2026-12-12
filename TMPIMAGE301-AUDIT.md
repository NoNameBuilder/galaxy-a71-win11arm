# TMPIMAGE301 audit — `tmp/phase-*` census #301 (REPORT ONLY)
Lane TMPIMAGE301. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage301/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage301-*.log`.
Harness: `scripts/test-tmpimage301.py`.
Sources read: `TMPIMAGE300-AUDIT.md` (30 dirs excl. own scan, 5 nonzero
7617487 B depth≤2 / 1366764511 B du at that census; 25 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.490h /
drivers2 8.995h / pack10 7.494h remaining then at
2026-12-12T12:57:11+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6489432064 at TMPIMAGE300),
`ASSETS285-AUDIT.md` sibling snapshot-or-absent: PRESENT 26881 at probe below (logs 10, scratch False); PRESENT at TMPIMAGE300 probe.
Primary evidence: `logs/phase-tmpimage301-census.log` (probe
  2026-12-12T13:00:07+02:00, cutoff 2026-12-11T13:00:07+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status215 audit ABSENT logs 2 scratch True;
release262 audit PRESENT 30397 logs 5 scratch False;
hangsynth201 audit ABSENT logs 6 scratch False;
health274 audit ABSENT logs 18 scratch True;
assets285 audit PRESENT 26881 logs 10 scratch False;
stockready57 audit ABSENT logs 0 scratch False;
push313 audit PRESENT 4768 logs 8 scratch False;
tmpimage301 audit ABSENT logs 1 scratch True;
ACTIVE_NAMES phase-status215 phase-release262 phase-hangsynth201 phase-health274 phase-assets285 phase-stockready57 phase-push313 phase-tmpimage301.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
2 of 7 briefed slots excl. own (phase-health274, phase-status215 present; phase-assets285, phase-hangsynth201, phase-push313, phase-release262, phase-stockready57 no dir at snapshot).
Own `phase-tmpimage301` excluded from counts.
Churn TMPIMAGE300 probe (2026-12-12T12:57:11+02:00) -> this probe scan (2026-12-12T13:00:07+02:00):
`phase-hangsynth201` dir gone vs TMPIMAGE300 census scan;
`phase-push313` dir gone vs TMPIMAGE300 census scan;
`phase-release261` dir gone vs TMPIMAGE300 census scan;
`phase-status214` dir gone vs TMPIMAGE300 census scan;
`phase-health274`, `phase-status215`, dirs new at census snapshot scan vs TMPIMAGE300 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS285 audit PRESENT 26881 at probe (logs 10, scratch False); sibling snapshot recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 28 -> 28 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6444163072 at probe
 (census log). TMPIMAGE300 probe token 6489432064.
DF_FREE_END 6448283648 at census end.
Arithmetic: 7615140-7617487=-2347
Arithmetic: 1366762164-1366764511=-2347
Arithmetic: 1367084995-1367087342=-2347
Arithmetic: 28-30=-2
Arithmetic: 4-5=-1
Arithmetic: 24-25=-1
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6444163072-6489432064=-45268992
Arithmetic: 6448283648-6444163072=4120576
Arithmetic: 6448283648-6489395200=-41111552
Arithmetic: 7.490-7.442=0.048
Arithmetic: 8.995-8.946=0.049
Arithmetic: 7.494-7.445=0.049
Arithmetic: 7617487-2347=7615140
Arithmetic: 1366764511-2347=1366762164
Arithmetic: 1367087342-2347=1367084995
Live free vs TMPIMAGE300 probe by -45268992 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6444163072 token carried for next census.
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
- DF_FREE_LIVE 6444163072
- DF_FREE_END 6448283648

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-300 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage301` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status215/release262/hangsynth201/health274/assets285/stockready57/push313 + own — tmp/phase-status215 tmp/phase-release262 tmp/phase-hangsynth201 tmp/phase-health274 tmp/phase-assets285 tmp/phase-stockready57 tmp/phase-push313 tmp/phase-tmpimage301 — 2 of 7 briefed present at snapshot scan: health274, status215);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa).

Derived ACTIVE live at probe: status215 audit ABSENT logs 2 scratch True; release262 audit PRESENT 30397 logs 5 scratch False; hangsynth201 audit ABSENT logs 6 scratch False; health274 audit ABSENT logs 18 scratch True; assets285 audit PRESENT 26881 logs 10 scratch False; stockready57 audit ABSENT logs 0 scratch False; push313 audit PRESENT 4768 logs 8 scratch False; tmpimage301 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE300

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE300:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 2026-12-11T23:00:03+02:00. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-health274` (0 zero), `phase-status215` (0 zero). Gone vs TMPIMAGE300 census scan: `phase-hangsynth201` (2347 nonzero), `phase-push313` (0 zero), `phase-release261` (0 zero), `phase-status214` (0 zero). Changed among survivors: none nonzero (health274/status215 zero new); guard/ipa/muperfect exact, other survivors zero unchanged.
Phase dirs excl. own 30 -> 28 (-2; +2 new -4 gone = -2; scan snapshot 28, census end 28).
Depth≤2 nonzero total 7617487 -> 7615140 (-2347; new nonzero dirs 0, gone nonzero 2347, survivor gain 0, net nonzero 4 (5 -> 4), net zero 24 (25 -> 24), guard/ipa/muperfect delta 0).
DU nonzero total 1366764511 -> 1366762164 (-2347). All-phase du
total 1367087342 -> 1367084995 (-2347). Zero count 25 -> 24
(depth≤2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS285 audit PRESENT 26881 at probe (logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE300 audit PRESENT (see prior census). status215 audit ABSENT logs 2 scratch True; release262 audit PRESENT 30397 logs 5 scratch False; hangsynth201 audit ABSENT logs 6 scratch False; health274 audit ABSENT logs 18 scratch True; assets285 audit PRESENT 26881 logs 10 scratch False; stockready57 audit ABSENT logs 0 scratch False; push313 audit PRESENT 4768 logs 8 scratch False; tmpimage301 audit ABSENT logs 1 scratch True.
Endprobe churn +0 (28 -> 28).
Briefed-ACTIVE absent dirs at scan: tmp/phase-assets285, tmp/phase-hangsynth201, tmp/phase-push313, tmp/phase-release262, tmp/phase-stockready57 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-health274, tmp/phase-status215.
Briefed set change vs TMPIMAGE300: status215 replaces status214, release262 replaces release261, health274 replaces health273, assets285 replaces assets284, stockready57 replaces photorec52, tmpimage301 replaces tmpimage300 (superseded briefed set this lane; hangsynth201/push313 carried).
Guard trio fd10/drivers2/pack10 remaining then 7.490/8.995/7.494 at TMPIMAGE300 probe -> now 7.442/8.946/7.445 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T13:00:07+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.733h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.802h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.103h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.350h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.039h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 8.946h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.442h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.009h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.008h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.007h) |
| tmp/phase-health274 | 0 | 0 | 0 | 2026-12-12T12:59:15+02:00 | 2026-12-12T12:59:15+02:00 | ZERO (ACTIVE briefed <24h, 0.014h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.007h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 17.289h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.002h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.003h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 14.001h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.445h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.654h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.552h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.953h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.953h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.953h) |
| tmp/phase-status215 | 0 | 0 | 0 | 2026-12-12T12:59:23+02:00 | 2026-12-12T12:59:23+02:00 | ZERO (ACTIVE briefed <24h, 0.012h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.952h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 17.165h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.553h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.653h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.962h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-assets285, tmp/phase-hangsynth201, tmp/phase-push313, tmp/phase-release262, tmp/phase-stockready57 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-health274, tmp/phase-status215.
Endprobe churn: scan 28 -> census end 28 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS285 sibling audit PRESENT 26881 at probe (logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
2 of 7 briefed slots excl. own at snapshot scan; census end 28 excl. own).
Nonzero depth≤2 total 7615140 B; nonzero `du -sb` total
1366762164 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367084995 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.911h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (17.289h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(15.054h old); touch newest 2026-12-11T19:50:13+02:00 (17.165h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T13:00:07+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE300/TMPIMAGE299/TMPRECLAIM1, re-timed live
at probe 2026-12-12T13:00:07+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE300 tokens
(untouched vs TMPIMAGE300); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.442 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 8.946 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.445 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T13:00:07+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.442h remaining),
2026-12-12T21:56:52+02:00 (drivers2, 8.946h remaining),
2026-12-12T20:26:51+02:00 (pack10, 7.445h remaining).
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
status215/release262/hangsynth201/health274/assets285/stockready57/push313/tmpimage301 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE300 hours 7.490/8.995/7.494 at its probe, TMPIMAGE299 hours 7.520/9.024/7.523 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage301.py` (stdlib, `nice -n 10`): audit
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
remaining 7.442/8.946/7.445,
prior 7.490/8.995/7.494,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status215
tmp/phase-release262 tmp/phase-hangsynth201
tmp/phase-health274 tmp/phase-assets285
tmp/phase-stockready57 tmp/phase-push313
tmp/phase-tmpimage301
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health274
tmp/phase-status215
tmp/stockxbl/xbl.elf,
delta arithmetic 7615140-7617487=-2347,
delta arithmetic 1366762164-1366764511=-2347,
delta arithmetic 1367084995-1367087342=-2347,
delta arithmetic 28-30=-2,
delta arithmetic 4-5=-1,
delta arithmetic 24-25=-1,
delta arithmetic 11997+1668659+117808+5816676=7615140,
delta arithmetic 430722241+929689528+117808+6232587=1366762164,
delta arithmetic 1366762164+322831=1367084995,
delta arithmetic 1366644356+117808=1366762164,
6444163072, 6489432064,
-45268992,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage301-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage301/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage301-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage301-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage301-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage301-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage301.py`,
`logs/phase-tmpimage301-*.log`.
