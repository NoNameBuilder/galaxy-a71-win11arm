# TMPIMAGE279 audit — `tmp/phase-*` census #279 (REPORT ONLY)
Lane TMPIMAGE279. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage279/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage279-*.log`.
Harness: `scripts/test-tmpimage279.py`.
Sources read: `TMPIMAGE278-AUDIT.md` (29 dirs excl. own scan, 7 nonzero
7671742 predecessor token 7671742 B depth≤2 / 1366818766 B du,
22 zero, stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 8.199h /
drivers2 9.703h / pack10 8.202h remaining then at
2026-12-12T12:14:42+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6793539584 at TMPIMAGE278), `ASSETS265-AUDIT.md` sibling
snapshot-or-absent (PRESENT 22822 at probe below, logs 6, scratch True).
Primary evidence: `logs/phase-tmpimage279-census.log` (probe
2026-12-12T12:16:42+02:00, cutoff 2026-12-11T12:16:42+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status202 audit PRESENT 61162 logs 7 scratch False;
release240 audit PRESENT 30333 logs 5 scratch False;
hangsynth189 audit ABSENT logs 0 scratch False;
health256 audit PRESENT 16527 logs 18 scratch True;
assets265 audit PRESENT 22822 logs 6 scratch True;
devsess50 audit PRESENT 20804 logs 7 scratch False;
push301 audit ABSENT logs 1 scratch True;
tmpimage279 audit ABSENT logs 1 scratch True (own census log at probe).
ACTIVE_NAMES phase-status202 phase-release240 phase-hangsynth189 phase-health256 phase-assets265 phase-devsess50 phase-push301 phase-tmpimage279.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-health256, phase-assets265, phase-push301 present; phase-status202, phase-release240, phase-hangsynth189, phase-devsess50 no dir at snapshot).
Own `phase-tmpimage279` excluded from counts.
Churn TMPIMAGE278 probe (2026-12-12T12:14:42+02:00) -> this probe scan (2026-12-12T12:16:42+02:00):
`phase-assets265`, `phase-health256`, `phase-push301`, `phase-release241`, `phase-status203` dirs new at census snapshot scan vs TMPIMAGE278 census scan;
`phase-hangsynth188`, `phase-pitgate47`, `phase-status202` dirs gone vs TMPIMAGE278 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS265 audit PRESENT 22822 at probe (logs 6, scratch True); sibling snapshot recorded (PRESENT at probe).
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 31 -> 31 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6757588992 at probe
(census log). TMPIMAGE278 probe token 6793539584.
DF_FREE_END 6757163008 at census end (churn during census).
Arithmetic: 7639022-7671742=-32720
Arithmetic: 1366786046-1366818766=-32720
Arithmetic: 1367108877-1367141597=-32720
Arithmetic: 31-29=2
Arithmetic: 7-7=0
Arithmetic: 24-22=2
Arithmetic: 3355+18293+2234-49811-40-6751=-32720
Arithmetic: 1668659+11997+5816676+117808+3355+18293+2234=7639022
Arithmetic: 929689528+430722241+6232587+117808+3355+18293+2234=1366786046
Arithmetic: 1366786046+322831=1367108877
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+2234=1366764398
Arithmetic: 1366764398+3355=1366767753
Arithmetic: 1366767753+18293=1366786046
Arithmetic: 6757588992-6793539584=-35950592
Arithmetic: 6757163008-6757588992=-425984
Arithmetic: 6757588992-6793519104=-35930112
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 8.199-8.165=0.034
Arithmetic: 9.703-9.669=0.034
Arithmetic: 8.202-8.169=0.033
Live free vs TMPIMAGE278 probe by -35950592 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6757588992 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7639022
- NONZERO_TOTAL_BYTES_DU 1366786046
- ALL_PHASE_DU_TOTAL 1367108877
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6757588992
- DF_FREE_END 6757163008

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-278 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage279` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status202/release240/hangsynth189/health256/assets265/devsess50/push301 + own — tmp/phase-status202 tmp/phase-release240 tmp/phase-hangsynth189 tmp/phase-health256 tmp/phase-assets265 tmp/phase-devsess50 tmp/phase-push301 tmp/phase-tmpimage279 — 3 of 7 briefed present at snapshot scan: health256, assets265, push301);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-release241, phase-status203).

## Delta vs TMPIMAGE278

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE278:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets265` (3355 nonzero, ACTIVE briefed), `phase-health256` (18293 nonzero, ACTIVE briefed), `phase-push301` (2234 nonzero, ACTIVE briefed), `phase-release241` (0 zero, ACTIVE-UNKNOWN), `phase-status203` (0 zero, ACTIVE-UNKNOWN). Gone vs TMPIMAGE278 census scan: `phase-hangsynth188` (49811 nonzero), `phase-pitgate47` (40 nonzero), `phase-status202` (6751 nonzero). Changed guard/ipa/muperfect: none.
Phase dirs excl. own 29 -> 31 (+2; +5 new (assets265, health256, push301, release241, status203) -3 gone (hangsynth188, pitgate47, status202) = +2; scan snapshot 31, census end 31).
Depth≤2 nonzero total 7671742 -> 7639022 (-32720; assets265 0 -> 3355 new, health256 0 -> 18293 new, push301 0 -> 2234 new, release241/status203 zero new, hangsynth188 49811 -> 0 gone, pitgate47 40 -> 0 gone, status202 6751 -> 0 gone, new nonzero +3 dir, gone nonzero -3 dir, net nonzero 0 (7 -> 7), net zero +2 (22 -> 24), guard/ipa/muperfect delta 0, net -32720).
DU nonzero total 1366818766 -> 1366786046 (-32720). All-phase du
total 1367141597 -> 1367108877 (-32720). Zero count 22 -> 24
(depth≤2; new zero release241/status203 +2 zero, new nonzero assets265/health256/push301 no zero effect, gone nonzero hangsynth188/pitgate47/status202 -3 nonzero no zero effect, net +2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS265 audit PRESENT 22822 at probe (logs 6, scratch True at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE278 audit PRESENT (see prior census). Status202 audit PRESENT at probe (61162, logs 7, scratch False); release240 PRESENT at probe (30333, logs 5, scratch False); hangsynth189 ABSENT at probe (logs 0, scratch False); health256 PRESENT at probe (16527, logs 18, scratch True); assets265 PRESENT at probe (22822, logs 6, scratch True); devsess50 PRESENT at probe (20804, logs 7, scratch False); push301 ABSENT at probe (logs 1, scratch True). Endprobe churn 0 (31 -> 31).
Briefed-ACTIVE absent dirs at scan: tmp/phase-status202, tmp/phase-release240, tmp/phase-hangsynth189, tmp/phase-devsess50 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-health256, tmp/phase-assets265, tmp/phase-push301.
Guard trio fd10/drivers2/pack10 remaining then 8.199/9.703/8.202 at TMPIMAGE278 probe -> now 8.165/9.669/8.169 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:16:42+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.010h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.078h) |
| tmp/phase-assets265 | 3355 | 3355 | 1 | 2026-12-12T12:16:09+02:00 | 2026-12-12T12:16:09+02:00 | ACTIVE briefed (<24h, 0.009h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.379h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.627h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.315h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.669h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 8.165h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.285h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.285h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.284h) |
| tmp/phase-health256 | 18293 | 18293 | 2 | 2026-12-12T12:16:39+02:00 | 2026-12-12T12:16:39+02:00 | ACTIVE briefed (<24h, 0.001h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.284h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 16.566h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.278h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.279h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.278h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 8.169h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.931h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.829h) |
| tmp/phase-push301 | 2234 | 2234 | 1 | 2026-12-12T12:15:41+02:00 | 2026-12-12T12:15:41+02:00 | ACTIVE briefed (<24h, 0.017h) |
| tmp/phase-release241 | 0 | 0 | 0 | 2026-12-12T12:16:42+02:00 | 2026-12-12T12:16:42+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.000h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.230h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.230h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.229h) |
| tmp/phase-status203 | 0 | 0 | 0 | 2026-12-12T12:16:42+02:00 | 2026-12-12T12:16:42+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.000h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.229h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.442h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.829h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.929h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.239h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status202, tmp/phase-release240, tmp/phase-hangsynth189, tmp/phase-devsess50 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-health256, tmp/phase-assets265, tmp/phase-push301.
Endprobe churn: scan 31 -> census end 31 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS265 sibling audit PRESENT 22822 at probe (logs 6, scratch True at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 31 excl. own).
Nonzero depth≤2 total 7639022 B; nonzero `du -sb` total
1366786046 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367108877 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.188h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (16.566h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.331h old); touch newest 2026-12-11T19:50:13+02:00 (16.442h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:16:42+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE278/TMPIMAGE277/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:16:42+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE278 tokens
(untouched vs TMPIMAGE278); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 8.165 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.669 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 8.169 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:16:42+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 8.165h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 9.669h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 8.169h remaining). Live depth≤2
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
status202/release240/hangsynth189/health256/assets265/devsess50/push301/tmpimage279 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE278 hours 8.199/9.703/8.202 at its probe, TMPIMAGE277 hours 8.232/9.736/8.236 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage279.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7639022,
NONZERO_TOTAL_BYTES_DU 1366786046, ALL_PHASE_DU_TOTAL 1367108877,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 8.165/9.669/8.169,
prior 8.199/9.703/8.202,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status202
tmp/phase-release240 tmp/phase-hangsynth189
tmp/phase-health256 tmp/phase-assets265
tmp/phase-devsess50 tmp/phase-push301
tmp/phase-tmpimage279
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-hangsynth188
tmp/phase-pitgate47 tmp/phase-assets263
tmp/phase-status201 tmp/phase-health254
tmp/stockxbl/xbl.elf,
delta arithmetic 7639022-7671742=-32720,
1366786046-1366818766=-32720, 1367108877-1367141597=-32720,
31-29=2, 7-7=0, 24-22=2,
6757588992, 6793539584,
-35950592, -425984, 6757163008, -35930112, -32720,
3355, 18293, 2234, 49811, 40, 6751, 61162, 30333, 22822, 20804, 16527, 17.188, 16.566, 16.442, 14.331,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage279-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage279/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage279-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage279-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage279-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage279-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage279.py`,
`logs/phase-tmpimage279-*.log`.
