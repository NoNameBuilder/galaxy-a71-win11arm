# TMPIMAGE295 audit — `tmp/phase-*` census #295 (REPORT ONLY)
Lane TMPIMAGE295. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage295/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage295-*.log`.
Harness: `scripts/test-tmpimage295.py`.
Sources read: `TMPIMAGE294-AUDIT.md` (31 dirs excl. own scan, 7 nonzero
7627553 B depth≤2 / 1366774577 B du at that census; 24 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.662h /
drivers2 9.166h / pack10 7.665h remaining then at
2026-12-12T12:46:55+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6621458432 at TMPIMAGE294),
`ASSETS280-AUDIT.md` sibling snapshot-or-absent: ABSENT at probe below (logs 4, scratch True).
Primary evidence: `logs/phase-tmpimage295-census.log` (probe
  2026-12-12T12:48:27+02:00, cutoff 2026-12-11T12:48:27+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status212 audit ABSENT logs 2 scratch True;
release256 audit PRESENT 30316 logs 5 scratch False;
hangsynth198 audit ABSENT logs 1 scratch True;
health270 audit PRESENT 23000 logs 18 scratch False;
assets280 audit ABSENT logs 4 scratch True;
phoneready53 audit PRESENT 11586 logs 7 scratch False;
push310 audit PRESENT 4550 logs 8 scratch False;
tmpimage295 audit ABSENT logs 1 scratch True;
ACTIVE_NAMES phase-assets280 phase-health270 phase-hangsynth198 phase-phoneready53 phase-push310 phase-release256 phase-status212 phase-tmpimage295.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-status212, phase-hangsynth198, phase-assets280 present; phase-release256, phase-health270, phase-phoneready53, phase-push310 no dir at snapshot).
Own `phase-tmpimage295` excluded from counts.
Churn TMPIMAGE294 probe (2026-12-12T12:46:55+02:00) -> this probe scan (2026-12-12T12:48:27+02:00):
`phase-assets279` dir gone vs TMPIMAGE294 census scan;
`phase-push310` dir gone vs TMPIMAGE294 census scan;
`phase-release256` dir gone vs TMPIMAGE294 census scan;
`phase-status211` dir gone vs TMPIMAGE294 census scan;
`phase-assets280`, `phase-status212`, dirs new at census snapshot scan vs TMPIMAGE294 census scan;
`phase-hangsynth198` survivor changed 0 -> 483588 B depth≤2/du;
guard trio + ipa + muperfect unchanged;
ASSETS280 audit ABSENT at probe (logs 4, scratch True); sibling snapshot recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 29 -> 29 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6617104384 at probe
 (census log). TMPIMAGE294 probe token 6621458432.
DF_FREE_END 6617104384 at census end (same probe second).
Arithmetic: 8101671-7627553=474118
Arithmetic: 1367248695-1366774577=474118
Arithmetic: 1367571526-1367097408=474118
Arithmetic: 29-31=-2
Arithmetic: 6-7=-1
Arithmetic: 23-24=-1
Arithmetic: 2943+11997+1668659+483588+117808+5816676=8101671
Arithmetic: 2943+430722241+929689528+483588+117808+6232587=1367248695
Arithmetic: 1367248695+322831=1367571526
Arithmetic: 1366644356+2943+483588+117808=1367248695
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6617104384-6621458432=-4354048
Arithmetic: 6617104384-6617104384=0
Arithmetic: 6617104384-6621458432=-4354048
Arithmetic: 7.662-7.636=0.026
Arithmetic: 9.166-9.140=0.026
Arithmetic: 7.665-7.640=0.025
Arithmetic: 2965+1693+7755=12413
Arithmetic: 2943-12413+483588=474118
Arithmetic: 7627553+474118=8101671
Arithmetic: 1366774577+474118=1367248695
Arithmetic: 1367097408+474118=1367571526
Live free vs TMPIMAGE294 probe by -4354048 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6617104384 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 8101671
- NONZERO_TOTAL_BYTES_DU 1367248695
- ALL_PHASE_DU_TOTAL 1367571526
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6617104384
- DF_FREE_END 6617104384

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-294 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage295` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status212/release256/hangsynth198/health270/assets280/phoneready53/push310 + own — tmp/phase-status212 tmp/phase-release256 tmp/phase-hangsynth198 tmp/phase-health270 tmp/phase-assets280 tmp/phase-phoneready53 tmp/phase-push310 tmp/phase-tmpimage295 — 3 of 7 briefed present at snapshot scan: status212, hangsynth198, assets280);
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

Derived ACTIVE live at probe: status212 audit ABSENT logs 2 scratch True (dir present scan, ZERO); release256 audit PRESENT 30316 logs 5 scratch False (no dir at scan); hangsynth198 audit ABSENT logs 1 scratch True (dir present scan, 483588 B); health270 audit PRESENT 23000 logs 18 scratch False (no dir at scan); assets280 audit ABSENT logs 4 scratch True (dir present scan, 2943 B); phoneready53 audit PRESENT 11586 logs 7 scratch False (no dir at scan); push310 audit PRESENT 4550 logs 8 scratch False (no dir at scan).

## Delta vs TMPIMAGE294

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE294:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets280` (2943 nonzero), `phase-status212` (0 zero). Gone vs TMPIMAGE294 census scan: `phase-assets279` (2965 nonzero), `phase-push310` (1693 nonzero), `phase-release256` (0 zero), `phase-status211` (7755 nonzero). Changed among survivors: `phase-hangsynth198` 0 -> 483588 B (483588 nonzero gain; guard/ipa/muperfect exact, other survivors zero unchanged).
Phase dirs excl. own 31 -> 29 (-2; +2 new -4 gone = -2; scan snapshot 29, census end 29).
Depth≤2 nonzero total 7627553 -> 8101671 (+474118; new nonzero dirs 2943, gone nonzero 12413, survivor gain 483588, net nonzero 6 (7 -> 6), net zero 23 (24 -> 23), guard/ipa/muperfect delta 0).
DU nonzero total 1366774577 -> 1367248695 (+474118). All-phase du
total 1367097408 -> 1367571526 (+474118). Zero count 24 -> 23
(depth≤2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS280 audit ABSENT at probe (logs 4, scratch True at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE294 audit PRESENT (see prior census). status212 ABSENT at probe (logs 2, scratch True). release256 PRESENT 30316 at probe (logs 5, scratch False). hangsynth198 ABSENT at probe (logs 1, scratch True). health270 PRESENT 23000 at probe (logs 18, scratch False). assets280 ABSENT at probe (logs 4, scratch True). phoneready53 PRESENT 11586 at probe (logs 7, scratch False). push310 PRESENT 4550 at probe (logs 8, scratch False).
Endprobe churn +0 (29 -> 29).
Briefed-ACTIVE absent dirs at scan: tmp/phase-release256 no dir at snapshot scan, tmp/phase-health270 no dir at snapshot scan, tmp/phase-phoneready53 no dir at snapshot scan, tmp/phase-push310 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status212, tmp/phase-hangsynth198, tmp/phase-assets280.
Briefed set change vs TMPIMAGE294: status212 replaces status211, health270/phoneready53 replace shafix101/photorec51, assets280 replaces assets279 (superseded briefed set this lane; release256/hangsynth198/push310 carried).
Guard trio fd10/drivers2/pack10 remaining then 7.662/9.166/7.665 at TMPIMAGE294 probe -> now 7.636/9.140/7.640 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:48:27+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.539h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.607h) |
| tmp/phase-assets280 | 2943 | 2943 | 1 | 2026-12-12T12:48:00+02:00 | 2026-12-12T12:48:00+02:00 | ACTIVE briefed nonzero (<24h, 0.007h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.908h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.156h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.844h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.140h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.636h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.814h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.814h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.813h) |
| tmp/phase-hangsynth198 | 483588 | 483588 | 10 | 2026-12-12T12:48:25+02:00 | 2026-12-12T12:48:25+02:00 | ACTIVE briefed nonzero (<24h, 0.001h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.813h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 17.095h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.807h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.808h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.807h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.640h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.460h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.358h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.759h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.759h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.758h) |
| tmp/phase-status212 | 0 | 0 | 0 | 2026-12-12T12:48:01+02:00 | 2026-12-12T12:48:01+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.007h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.758h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.971h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.358h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.458h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.768h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release256 no dir at snapshot scan, tmp/phase-health270 no dir at snapshot scan, tmp/phase-phoneready53 no dir at snapshot scan, tmp/phase-push310 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status212, tmp/phase-hangsynth198, tmp/phase-assets280.
Endprobe churn: scan 29 -> census end 29 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS280 sibling audit ABSENT at probe (logs 4, scratch True at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 29 excl. own).
Nonzero depth≤2 total 8101671 B; nonzero `du -sb` total
1367248695 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367571526 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.717h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (17.095h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.860h old); touch newest 2026-12-11T19:50:13+02:00 (16.971h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:48:27+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE294/TMPIMAGE293/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:48:27+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE294 tokens
(untouched vs TMPIMAGE294); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.636 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.140 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.640 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:48:27+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.636h remaining), 
2026-12-12T21:56:52+02:00 (drivers2, 9.140h remaining), 
2026-12-12T20:26:51+02:00 (pack10, 7.640h remaining).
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
status212/release256/hangsynth198/health270/assets280/phoneready53/push310/tmpimage295 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE294 hours 7.662/9.166/7.665 at its probe, TMPIMAGE293 hours 7.699/9.204/7.703 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage295.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 8101671,
NONZERO_TOTAL_BYTES_DU 1367248695, ALL_PHASE_DU_TOTAL 1367571526,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.636/9.140/7.640,
prior 7.662/9.166/7.665,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status212
tmp/phase-release256 tmp/phase-hangsynth198
tmp/phase-health270 tmp/phase-assets280
tmp/phase-phoneready53 tmp/phase-push310
tmp/phase-tmpimage295
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets280
tmp/phase-hangsynth198 tmp/phase-status212
tmp/stockxbl/xbl.elf,
delta arithmetic 8101671-7627553=474118,
delta arithmetic 1367248695-1366774577=474118,
delta arithmetic 1367571526-1367097408=474118,
delta arithmetic 29-31=-2,
delta arithmetic 6-7=-1,
delta arithmetic 23-24=-1,
delta arithmetic 2943+11997+1668659+483588+117808+5816676=8101671,
delta arithmetic 2943+430722241+929689528+483588+117808+6232587=1367248695,
delta arithmetic 1367248695+322831=1367571526,
delta arithmetic 1366644356+2943+483588+117808=1367248695,
6617104384, 6621458432,
-4354048,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage295-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage295/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage295-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage295-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage295-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage295-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage295.py`,
`logs/phase-tmpimage295-*.log`.
