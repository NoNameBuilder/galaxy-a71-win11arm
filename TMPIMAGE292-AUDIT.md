# TMPIMAGE292 audit — `tmp/phase-*` census #292 (REPORT ONLY)
Lane TMPIMAGE292. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage292/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage292-*.log`.
Harness: `scripts/test-tmpimage292.py`.
Sources read: `TMPIMAGE291-AUDIT.md` (28 dirs excl. own scan, 5 nonzero
7655593 B depth≤2 / 1366802617 B du at this census — see Tokens;
291 depth≤2 7620749 B / du 1366767773 B, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.758h /
drivers2 9.262h / pack10 7.762h remaining then at
2026-12-12T12:41:07+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6397624320 at TMPIMAGE291),
`ASSETS277-AUDIT.md` sibling snapshot-or-absent: ABSENT at probe below (logs 4, scratch True).
Primary evidence: `logs/phase-tmpimage292-census.log` (probe
2026-12-12T12:42:33+02:00, cutoff 2026-12-11T12:42:33+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status210 audit ABSENT logs 2 scratch True;
release253 audit PRESENT 30238 logs 2 scratch True;
hangsynth197 audit ABSENT logs 1 scratch True;
health267 audit PRESENT 20987 logs 17 scratch True;
assets277 audit ABSENT logs 4 scratch True;
stocksess54 audit PRESENT 17766 logs 6 scratch False;
push308 audit ABSENT logs 4 scratch True;
tmpimage292 audit ABSENT logs 1 scratch True (own census log at probe);
tmpimage291 audit PRESENT 21190 logs 6 scratch False.
ACTIVE_NAMES phase-assets277 phase-hangsynth197 phase-health267 phase-push308 phase-release253 phase-status210 phase-stocksess54 phase-tmpimage292.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
6 of 7 briefed slots excl. own (phase-assets277, phase-hangsynth197, phase-health267, phase-push308, phase-release253, phase-status210 present; phase-stocksess54 no dir at snapshot).
Own `phase-tmpimage292` excluded from counts.
Churn TMPIMAGE291 probe (2026-12-12T12:41:07+02:00) -> this probe scan (2026-12-12T12:42:33+02:00):
`phase-status209` dir gone vs TMPIMAGE291 census scan;
`phase-assets277`, `phase-hangsynth197`, `phase-health267`, `phase-release253`, `phase-status210` dirs new at census snapshot scan vs TMPIMAGE291 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS277 audit ABSENT at probe (logs 4, scratch True); sibling snapshot recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 32 -> 32 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6387224576 at probe
(census log). TMPIMAGE291 probe token 6397624320.
DF_FREE_END 6387191808 at census end (churn during census).
Arithmetic: 7655593-7620749=34844
Arithmetic: 1366802617-1366767773=34844
Arithmetic: 1367125448-1367090604=34844
Arithmetic: 32-28=4
Arithmetic: 7-5=2
Arithmetic: 25-23=2
Arithmetic: 17353+14395+3096=34844
Arithmetic: 8705-5609=3096
Arithmetic: 1668659+11997+5816676+117808+17353+8705+14395=7655593
Arithmetic: 929689528+430722241+6232587+117808+17353+8705+14395=1366802617
Arithmetic: 1366802617+322831=1367125448
Arithmetic: 1366644356+117808+17353+8705+14395=1366802617
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6387224576-6397624320=-10399744
Arithmetic: 6387191808-6387224576=-32768
Arithmetic: 6387191808-6397624320=-10432512
Arithmetic: 6387191808-6374322176=12869632
Arithmetic: 7.758-7.734=0.024
Arithmetic: 9.262-9.239=0.023
Arithmetic: 7.762-7.738=0.024
Live free vs TMPIMAGE291 probe by -10399744 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6387224576 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 32
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7655593
- NONZERO_TOTAL_BYTES_DU 1366802617
- ALL_PHASE_DU_TOTAL 1367125448
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6387224576
- DF_FREE_END 6387191808

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-291 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage292` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status210/release253/hangsynth197/health267/assets277/stocksess54/push308 + own — tmp/phase-status210 tmp/phase-release253 tmp/phase-hangsynth197 tmp/phase-health267 tmp/phase-assets277 tmp/phase-stocksess54 tmp/phase-push308 tmp/phase-tmpimage292 — 6 of 7 briefed present at snapshot scan: assets277, hangsynth197, health267, push308, release253, status210);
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

Derived ACTIVE live at probe: status210 audit ABSENT logs 2 scratch True (dir present scan, 14395 B); release253 audit PRESENT 30238 logs 2 scratch True (dir present scan, ZERO); hangsynth197 audit ABSENT logs 1 scratch True (dir present scan, ZERO); health267 audit PRESENT 20987 logs 17 scratch True (dir present scan, ZERO); assets277 audit ABSENT logs 4 scratch True (dir present scan, 17353 B); stocksess54 audit PRESENT 17766 logs 6 scratch False (no dir at scan); push308 audit ABSENT logs 4 scratch True (dir present scan, 8705 B).

## Delta vs TMPIMAGE291

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE291:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets277` (17353 nonzero), `phase-hangsynth197` (0 zero), `phase-health267` (0 zero), `phase-release253` (0 zero), `phase-status210` (14395 nonzero). Gone vs TMPIMAGE291 census scan: `phase-status209` (0 zero). Changed among survivors: push308 5609 -> 8705 (+3096); other survivors unchanged (guard trio/ipa/muperfect exact; other survivors zero unchanged).
Phase dirs excl. own 28 -> 32 (+4; +5 new -1 gone (status209) = +4; scan snapshot 32, census end 32).
Depth≤2 nonzero total 7620749 -> 7655593 (+34844; new assets277 17353 + status210 14395, push308 delta +3096, gone dirs all zero, net nonzero +2 (5 -> 7), net zero +2 (23 -> 25), guard/ipa/muperfect delta 0).
DU nonzero total 1366767773 -> 1366802617 (+34844). All-phase du
total 1367090604 -> 1367125448 (+34844). Zero count 23 -> 25
(depth≤2; new zero hangsynth197/health267/release253 +3 zero, gone zero status209 -1 zero, new nonzero assets277/status210 +0 zero, net +2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS277 audit ABSENT at probe (logs 4, scratch True at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE291 audit PRESENT 21190 (see prior census). Status210 ABSENT at probe (logs 2, scratch True); release253 PRESENT at probe (30238, logs 2, scratch True); hangsynth197 ABSENT at probe (logs 1, scratch True); health267 PRESENT at probe (20987, logs 17, scratch True); assets277 ABSENT at probe (logs 4, scratch True); stocksess54 PRESENT at probe (17766, logs 6, scratch False); push308 ABSENT at probe (logs 4, scratch True). Endprobe churn +0 (32 -> 32).
Briefed-ACTIVE absent dirs at scan: tmp/phase-stocksess54 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets277, tmp/phase-hangsynth197, tmp/phase-health267, tmp/phase-push308, tmp/phase-release253, tmp/phase-status210.
Briefed set change vs TMPIMAGE291: status210 replaces status209, release253 replaces release252, hangsynth197 replaces hangsynth196, assets277 replaces assets276 (health267/stocksess54/push308 carried; superseded briefed set this lane).
Guard trio fd10/drivers2/pack10 remaining then 7.758/9.262/7.762 at TMPIMAGE291 probe -> now 7.734/9.239/7.738 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:42:33+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.441h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.509h) |
| tmp/phase-assets277 | 17353 | 17353 | 4 | 2026-12-12T12:41:59+02:00 | 2026-12-12T12:41:59+02:00 | ACTIVE briefed nonzero (<24h, 0.009h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.810h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.057h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.746h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.239h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.734h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.716h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.715h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.715h) |
| tmp/phase-hangsynth197 | 0 | 0 | 0 | 2026-12-12T12:42:11+02:00 | 2026-12-12T12:42:11+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.006h) |
| tmp/phase-health267 | 0 | 0 | 0 | 2026-12-12T12:41:47+02:00 | 2026-12-12T12:41:47+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.013h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.714h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 16.996h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.709h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.710h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.708h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.738h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.362h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.260h) |
| tmp/phase-push308 | 8705 | 8705 | 2 | 2026-12-12T12:41:13+02:00 | 2026-12-12T12:42:14+02:00 | ACTIVE briefed nonzero (<24h, 0.005h) |
| tmp/phase-release253 | 0 | 0 | 0 | 2026-12-12T12:42:08+02:00 | 2026-12-12T12:42:08+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.007h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.660h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.660h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.660h) |
| tmp/phase-status210 | 14395 | 14395 | 1 | 2026-12-12T12:42:05+02:00 | 2026-12-12T12:42:05+02:00 | ACTIVE briefed nonzero (<24h, 0.008h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.659h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.872h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.260h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.360h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.670h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-stocksess54 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets277, tmp/phase-hangsynth197, tmp/phase-health267, tmp/phase-push308, tmp/phase-release253, tmp/phase-status210.
Endprobe churn: scan 32 -> census end 32 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS277 sibling audit ABSENT at probe (logs 4, scratch True at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 32 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
6 of 7 briefed slots excl. own at snapshot scan; census end 32 excl. own).
Nonzero depth≤2 total 7655593 B; nonzero `du -sb` total
1366802617 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367125448 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.619h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (16.996h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.761h old); touch newest 2026-12-11T19:50:13+02:00 (16.872h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:42:33+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE291/TMPIMAGE290/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:42:33+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE291 tokens
(untouched vs TMPIMAGE291); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.734 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.239 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.738 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:42:33+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.734h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 9.239h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 7.738h remaining). Live depth≤2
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
status210/release253/hangsynth197/health267/assets277/stocksess54/push308/tmpimage292 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE291 hours 7.758/9.262/7.762 at its probe, TMPIMAGE290 hours 7.790/9.294/7.794 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage292.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 32, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7655593,
NONZERO_TOTAL_BYTES_DU 1366802617, ALL_PHASE_DU_TOTAL 1367125448,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.734/9.239/7.738,
prior 7.758/9.262/7.762,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status210
tmp/phase-release253 tmp/phase-hangsynth197
tmp/phase-health267 tmp/phase-assets277
tmp/phase-stocksess54 tmp/phase-push308
tmp/phase-tmpimage292
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-push308
tmp/phase-assets277 tmp/phase-hangsynth197 tmp/phase-health267
tmp/phase-release253 tmp/phase-status210 tmp/phase-status209
tmp/stockxbl/xbl.elf,
delta arithmetic 7655593-7620749=34844,
1366802617-1366767773=34844, 1367125448-1367090604=34844,
32-28=4, 7-5=2, 25-23=2,
6387224576, 6397624320,
-10399744, -10432512, -32768, 34844,
30238, 20987, 21190, 17766, 17.619, 16.996, 16.872, 14.761,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage292-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage292/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage292-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage292-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage292-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage292-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage292.py`,
`logs/phase-tmpimage292-*.log`.
