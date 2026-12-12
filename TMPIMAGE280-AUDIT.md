# TMPIMAGE280 audit — `tmp/phase-*` census #280 (REPORT ONLY)
Lane TMPIMAGE280. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage280/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage280-*.log`.
Harness: `scripts/test-tmpimage280.py`.
Sources read: `TMPIMAGE279-AUDIT.md` (31 dirs excl. own scan, 7 nonzero
7639022 predecessor token 7639022 B depth≤2 / 1366786046 B du,
24 zero, stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 8.165h /
drivers2 9.669h / pack10 8.169h remaining then at
2026-12-12T12:16:42+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6757588992 at TMPIMAGE279), `ASSETS266-AUDIT.md` sibling
snapshot-or-absent (PRESENT 23689 at probe below, logs 6, scratch True).
Primary evidence: `logs/phase-tmpimage280-census.log` (probe
2026-12-12T12:18:58+02:00, cutoff 2026-12-11T12:18:58+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status203 audit PRESENT 54409 logs 6 scratch False;
release242 audit PRESENT 29669 logs 3 scratch False;
hangsynth190 audit ABSENT logs 1 scratch True;
health257 audit PRESENT 16094 logs 19 scratch False;
assets266 audit PRESENT 23689 logs 6 scratch True;
phoneready50 audit PRESENT 10892 logs 5 scratch False;
push302 audit ABSENT logs 1 scratch True;
tmpimage280 audit ABSENT logs 1 scratch True (own census log at probe).
ACTIVE_NAMES phase-status203 phase-release242 phase-hangsynth190 phase-health257 phase-assets266 phase-phoneready50 phase-push302 phase-tmpimage280.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-hangsynth190, phase-assets266, phase-push302 present; phase-status203, phase-release242, phase-health257, phase-phoneready50 no dir at snapshot).
Own `phase-tmpimage280` excluded from counts.
Churn TMPIMAGE279 probe (2026-12-12T12:16:42+02:00) -> this probe scan (2026-12-12T12:18:58+02:00):
`phase-assets266`, `phase-hangsynth190`, `phase-push302` dirs new at census snapshot scan vs TMPIMAGE279 census scan;
`phase-health256`, `phase-assets265`, `phase-push301`, `phase-release241`, `phase-status203` dirs gone vs TMPIMAGE279 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS266 audit PRESENT 23689 at probe (logs 6, scratch True); sibling snapshot recorded (PRESENT at probe).
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 29 -> 29 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6716620800 at probe
(census log). TMPIMAGE279 probe token 6757588992.
DF_FREE_END 6716145664 at census end (churn during census).
Arithmetic: 7650666-7639022=11644
Arithmetic: 1366797690-1366786046=11644
Arithmetic: 1367120521-1367108877=11644
Arithmetic: 29-31=-2
Arithmetic: 6-7=-1
Arithmetic: 23-24=-1
Arithmetic: 3164+32362-3355-18293-2234=11644
Arithmetic: 1668659+11997+5816676+117808+3164+32362=7650666
Arithmetic: 929689528+430722241+6232587+117808+3164+32362=1366797690
Arithmetic: 1366797690+322831=1367120521
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+3164=1366765328
Arithmetic: 1366765328+32362=1366797690
Arithmetic: 6716620800-6757588992=-40968192
Arithmetic: 6716145664-6716620800=-475136
Arithmetic: 6716620800-6757163008=-40542208
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 8.165-8.127=0.038
Arithmetic: 9.669-9.631=0.038
Arithmetic: 8.169-8.131=0.038
Live free vs TMPIMAGE279 probe by -40968192 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6716620800 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7650666
- NONZERO_TOTAL_BYTES_DU 1366797690
- ALL_PHASE_DU_TOTAL 1367120521
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6716620800
- DF_FREE_END 6716145664

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-279 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage280` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status203/release242/hangsynth190/health257/assets266/phoneready50/push302 + own — tmp/phase-status203 tmp/phase-release242 tmp/phase-hangsynth190 tmp/phase-health257 tmp/phase-assets266 tmp/phase-phoneready50 tmp/phase-push302 tmp/phase-tmpimage280 — 3 of 7 briefed present at snapshot scan: hangsynth190, assets266, push302);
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

## Delta vs TMPIMAGE279

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE279:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets266` (3164 nonzero, ACTIVE briefed), `phase-hangsynth190` (32362 nonzero, ACTIVE briefed), `phase-push302` (0 zero, ACTIVE briefed). Gone vs TMPIMAGE279 census scan: `phase-assets265` (3355 nonzero), `phase-health256` (18293 nonzero), `phase-push301` (2234 nonzero), `phase-release241` (0 zero), `phase-status203` (0 zero). Changed guard/ipa/muperfect: none.
Phase dirs excl. own 31 -> 29 (-2; +3 new (assets266, hangsynth190, push302) -5 gone (assets265, health256, push301, release241, status203) = -2; scan snapshot 29, census end 29).
Depth≤2 nonzero total 7639022 -> 7650666 (+11644; assets266 0 -> 3164 new, hangsynth190 0 -> 32362 new, push302 zero new, assets265 3355 -> 0 gone, health256 18293 -> 0 gone, push301 2234 -> 0 gone, release241/status203 zero gone, new nonzero +2 dir, gone nonzero -3 dir, net nonzero -1 (7 -> 6), net zero -1 (24 -> 23), guard/ipa/muperfect delta 0, net +11644).
DU nonzero total 1366786046 -> 1366797690 (+11644). All-phase du
total 1367108877 -> 1367120521 (+11644). Zero count 24 -> 23
(depth≤2; new zero push302 +1 zero, new nonzero assets266/hangsynth190 no zero effect, gone zero release241/status203 -2 zero, gone nonzero assets265/health256/push301 no zero effect, net -1; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS266 audit PRESENT 23689 at probe (logs 6, scratch True at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE279 audit PRESENT (see prior census). Status203 audit PRESENT at probe (54409, logs 6, scratch False); release242 PRESENT at probe (29669, logs 3, scratch False); hangsynth190 ABSENT at probe (logs 1, scratch True); health257 PRESENT at probe (16094, logs 19, scratch False); assets266 PRESENT at probe (23689, logs 6, scratch True); phoneready50 PRESENT at probe (10892, logs 5, scratch False); push302 ABSENT at probe (logs 1, scratch True). Endprobe churn 0 (29 -> 29).
Briefed-ACTIVE absent dirs at scan: tmp/phase-status203, tmp/phase-release242, tmp/phase-health257, tmp/phase-phoneready50 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-hangsynth190, tmp/phase-assets266, tmp/phase-push302.
Guard trio fd10/drivers2/pack10 remaining then 8.165/9.669/8.169 at TMPIMAGE279 probe -> now 8.127/9.631/8.131 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:18:58+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.048h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.116h) |
| tmp/phase-assets266 | 3164 | 3164 | 1 | 2026-12-12T12:18:55+02:00 | 2026-12-12T12:18:55+02:00 | ACTIVE briefed (<24h, 0.001h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.417h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.665h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.353h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.631h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 8.127h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.323h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.323h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.322h) |
| tmp/phase-hangsynth190 | 32362 | 32362 | 1 | 2026-12-12T12:18:59+02:00 | 2026-12-12T12:18:59+02:00 | ACTIVE briefed (<24h, 0.000h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.322h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 16.603h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.316h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.317h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.315h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 8.131h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.969h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.867h) |
| tmp/phase-push302 | 0 | 0 | 0 | 2026-12-12T12:18:02+02:00 | 2026-12-12T12:18:02+02:00 | ZERO (ACTIVE briefed <24h, 0.016h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.267h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.267h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.267h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.266h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.479h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.867h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.967h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.277h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status203, tmp/phase-release242, tmp/phase-health257, tmp/phase-phoneready50 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-hangsynth190, tmp/phase-assets266, tmp/phase-push302.
Endprobe churn: scan 29 -> census end 29 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS266 sibling audit PRESENT 23689 at probe (logs 6, scratch True at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 29 excl. own).
Nonzero depth≤2 total 7650666 B; nonzero `du -sb` total
1366797690 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367120521 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.226h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (16.603h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.368h old); touch newest 2026-12-11T19:50:13+02:00 (16.479h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:18:58+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE279/TMPIMAGE278/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:18:58+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE279 tokens
(untouched vs TMPIMAGE279); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 8.127 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.631 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 8.131 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:18:58+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 8.127h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 9.631h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 8.131h remaining). Live depth≤2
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
status203/release242/hangsynth190/health257/assets266/phoneready50/push302/tmpimage280 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
pack10 guard 20:26:51, checkfix 20:39:06, winhostspec 21:20:57, drivers2 guard 21:56:52) —
re-census then. Prior TMPIMAGE279 hours 8.165/9.669/8.169 at its probe, TMPIMAGE278 hours 8.199/9.703/8.202 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage280.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7650666,
NONZERO_TOTAL_BYTES_DU 1366797690, ALL_PHASE_DU_TOTAL 1367120521,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 8.127/9.631/8.131,
prior 8.165/9.669/8.169,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status203
tmp/phase-release242 tmp/phase-hangsynth190
tmp/phase-health257 tmp/phase-assets266
tmp/phase-phoneready50 tmp/phase-push302
tmp/phase-tmpimage280
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets265
tmp/phase-health256 tmp/phase-push301
tmp/phase-release241 tmp/phase-status201
tmp/stockxbl/xbl.elf,
delta arithmetic 7650666-7639022=11644,
1366797690-1366786046=11644, 1367120521-1367108877=11644,
29-31=-2, 6-7=-1, 23-24=-1,
6716620800, 6757588992,
-40968192, -475136, 6716145664, -40542208, 11644,
3164, 32362, 3355, 18293, 2234, 54409, 29669, 23689, 10892, 16094, 17.226, 16.603, 16.479, 14.368,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage280-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage280/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage280-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage280-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage280-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage280-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage280.py`,
`logs/phase-tmpimage280-*.log`.
