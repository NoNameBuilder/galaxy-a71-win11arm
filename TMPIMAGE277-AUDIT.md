# TMPIMAGE277 audit — `tmp/phase-*` census #277 (REPORT ONLY)
Lane TMPIMAGE277. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage277/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage277-*.log`.
Harness: `scripts/test-tmpimage277.py`.
Sources read: `TMPIMAGE276-AUDIT.md` (29 dirs excl. own scan, 6 nonzero
7626948 predecessor token 7626948 B depth≤2 / 1366773972 B du,
23 zero, stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 8.254h /
drivers2 9.758h / pack10 8.258h remaining then at
2026-12-12T12:11:24+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6495203328 at TMPIMAGE276), `ASSETS263-AUDIT.md` sibling
snapshot-or-absent (PRESENT 22495 at probe below, logs 6, scratch True).
Primary evidence: `logs/phase-tmpimage277-census.log` (probe
2026-12-12T12:12:43+02:00, cutoff 2026-12-11T12:12:43+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status201 audit PRESENT 60023 logs 4 scratch True;
release238 audit PRESENT 30060 logs 5 scratch False;
hangsynth187 audit ABSENT logs 1 scratch True;
health254 audit ABSENT logs 15 scratch True;
assets263 audit PRESENT 22495 logs 6 scratch True;
phoneready49 audit PRESENT 11029 logs 7 scratch False;
push300 audit ABSENT logs 0 scratch True;
tmpimage277 audit ABSENT logs 1 scratch True (own census log at probe).
ACTIVE_NAMES phase-status201 phase-release238 phase-hangsynth187 phase-health254 phase-assets263 phase-phoneready49 phase-push300 phase-tmpimage277.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
5 of 7 briefed slots excl. own (phase-status201, phase-hangsynth187, phase-health254, phase-assets263, phase-push300 present; phase-release238, phase-phoneready49 no dir at snapshot).
Own `phase-tmpimage277` excluded from counts.
Churn TMPIMAGE276 probe (2026-12-12T12:11:24+02:00) -> this probe scan (2026-12-12T12:12:43+02:00):
`phase-assets263`, `phase-hangsynth187`, `phase-health254`, `phase-push300` dirs new at census snapshot scan vs TMPIMAGE276 census scan;
`phase-release238`, `phase-push299` dirs gone vs TMPIMAGE276 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS263 audit PRESENT 22495 at probe (logs 6, scratch True); sibling snapshot recorded (PRESENT at probe).
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 31 -> 31 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6476521472 at probe
(census log). TMPIMAGE276 probe token 6495203328.
DF_FREE_END 6443270144 at census end (churn during census).
Arithmetic: 7629528-7626948=2580
Arithmetic: 1366776552-1366773972=2580
Arithmetic: 1367099383-1367096803=2580
Arithmetic: 31-29=2
Arithmetic: 7-6=1
Arithmetic: 24-23=1
Arithmetic: 3169+1601-2190=2580
Arithmetic: 1668659+11997+5816676+117808+9618+3169+1601=7629528
Arithmetic: 430722241+929689528+6232587+117808+9618+3169+1601=1366776552
Arithmetic: 1366776552+322831=1367099383
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+9618=1366771782
Arithmetic: 1366771782+3169=1366774951
Arithmetic: 1366774951+1601=1366776552
Arithmetic: 6476521472-6495203328=-18681856
Arithmetic: 6443270144-6476521472=-33251328
Arithmetic: 6476521472-6495088640=-18567168
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 8.254-8.232=0.022
Arithmetic: 9.758-9.736=0.022
Arithmetic: 8.258-8.236=0.022
Live free vs TMPIMAGE276 probe by -18681856 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6476521472 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7629528
- NONZERO_TOTAL_BYTES_DU 1366776552
- ALL_PHASE_DU_TOTAL 1367099383
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6476521472
- DF_FREE_END 6443270144

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-276 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage277` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status201/release238/hangsynth187/health254/assets263/phoneready49/push300 + own — tmp/phase-status201 tmp/phase-release238 tmp/phase-hangsynth187 tmp/phase-health254 tmp/phase-assets263 tmp/phase-phoneready49 tmp/phase-push300 tmp/phase-tmpimage277 — 5 of 7 briefed present at snapshot scan: status201, hangsynth187, health254, assets263, push300);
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

## Delta vs TMPIMAGE276

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE276:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets263` (3169 nonzero, ACTIVE briefed), `phase-hangsynth187` (0 zero, ACTIVE briefed), `phase-health254` (0 zero, ACTIVE briefed), `phase-push300` (1601 nonzero, ACTIVE briefed). Gone vs TMPIMAGE276 census scan: `phase-release238` (2190 nonzero), `phase-push299` (0 zero). Changed guard/ipa/muperfect: none.
Phase dirs excl. own 29 -> 31 (+2; +4 new (assets263, hangsynth187, health254, push300) -2 gone (release238, push299) = +2; scan snapshot 31, census end 31).
Depth≤2 nonzero total 7626948 -> 7629528 (+2580; assets263 0 -> 3169 new, push300 0 -> 1601 new, release238 2190 -> 0 gone, hangsynth187/health254/push299 zero no size effect, new nonzero +2 dir, gone nonzero -1 dir, net nonzero +1 (6 -> 7), net zero +1 (23 -> 24), guard/ipa/muperfect delta 0, net +2580).
DU nonzero total 1366773972 -> 1366776552 (+2580). All-phase du
total 1367096803 -> 1367099383 (+2580). Zero count 23 -> 24
(depth≤2; gone nonzero release238 -1 zero effect, gone zero push299 -1 zero, new nonzero assets263/push300 no zero effect, new zero hangsynth187/health254 +2 zero, net +1; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS263 audit PRESENT 22495 at probe (logs 6, scratch True at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE276 audit PRESENT (see prior census). Status201 audit PRESENT at probe (60023, logs 4, scratch True); release238 PRESENT at probe (30060, logs 5, scratch False); hangsynth187 ABSENT at probe (logs 1, scratch True); health254 ABSENT at probe (logs 15, scratch True); assets263 PRESENT at probe (22495, logs 6, scratch True); phoneready49 PRESENT at probe (11029, logs 7, scratch False); push300 ABSENT at probe (logs 0, scratch True). Endprobe churn 0 (31 -> 31).
Briefed-ACTIVE absent dirs at scan: tmp/phase-release238, tmp/phase-phoneready49 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status201, tmp/phase-hangsynth187, tmp/phase-health254, tmp/phase-assets263, tmp/phase-push300.
Guard trio fd10/drivers2/pack10 remaining then 8.254/9.758/8.258 at TMPIMAGE276 probe -> now 8.232/9.736/8.236 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:12:43+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.943h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.012h) |
| tmp/phase-assets263 | 3169 | 3169 | 1 | 2026-12-12T12:12:38+02:00 | 2026-12-12T12:12:38+02:00 | ACTIVE briefed (<24h, 0.001h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.313h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.560h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.249h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.736h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 8.232h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.219h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.218h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.217h) |
| tmp/phase-hangsynth187 | 0 | 0 | 0 | 2026-12-12T12:11:53+02:00 | 2026-12-12T12:11:53+02:00 | ZERO (ACTIVE briefed <24h, 0.014h) |
| tmp/phase-health254 | 0 | 0 | 0 | 2026-12-12T12:12:26+02:00 | 2026-12-12T12:12:26+02:00 | ZERO (ACTIVE briefed <24h, 0.005h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.217h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 16.499h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.211h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.213h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.211h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 8.236h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.864h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.762h) |
| tmp/phase-push300 | 1601 | 1601 | 1 | 2026-12-12T12:12:07+02:00 | 2026-12-12T12:12:07+02:00 | ACTIVE briefed (<24h, 0.010h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.163h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.163h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.163h) |
| tmp/phase-status201 | 9618 | 9618 | 3 | 2026-12-12T12:11:03+02:00 | 2026-12-12T12:11:03+02:00 | ACTIVE briefed (<24h, 0.028h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.162h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.375h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.762h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.863h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.172h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release238, tmp/phase-phoneready49 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status201, tmp/phase-hangsynth187, tmp/phase-health254, tmp/phase-assets263, tmp/phase-push300.
Endprobe churn: scan 31 -> census end 31 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS263 sibling audit PRESENT 22495 at probe (logs 6, scratch True at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
5 of 7 briefed slots excl. own at snapshot scan; census end 31 excl. own).
Nonzero depth≤2 total 7629528 B; nonzero `du -sb` total
1366776552 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367099383 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.121h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (16.499h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.264h old); touch newest 2026-12-11T19:50:13+02:00 (16.375h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:12:43+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE276/TMPIMAGE275/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:12:43+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE276 tokens
(untouched vs TMPIMAGE276); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 8.232 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.736 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 8.236 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:12:43+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 8.232h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 9.736h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 8.236h remaining). Live depth≤2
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
status201/release238/hangsynth187/health254/assets263/phoneready49/push300/tmpimage277 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE276 hours 8.254/9.758/8.258 at its probe, TMPIMAGE275 hours 8.292/9.796/8.296 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage277.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7629528,
NONZERO_TOTAL_BYTES_DU 1366776552, ALL_PHASE_DU_TOTAL 1367099383,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 8.232/9.736/8.236,
prior 8.254/9.758/8.258,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status201
tmp/phase-release238 tmp/phase-hangsynth187
tmp/phase-health254 tmp/phase-assets263
tmp/phase-phoneready49 tmp/phase-push300
tmp/phase-tmpimage277
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-push299
tmp/phase-release238 tmp/phase-hangsynth187
tmp/stockxbl/xbl.elf,
delta arithmetic 7629528-7626948=2580,
1366776552-1366773972=2580, 1367099383-1367096803=2580,
31-29=2, 7-6=1, 24-23=1,
6476521472, 6495203328,
-18681856, -33251328, 6443270144, -18567168, 2580,
3169, 1601, 2190, 9618, 60023, 30060, 22495, 11029, 17.121, 16.499, 16.375, 14.264,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage277-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage277/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage277-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage277-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage277-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage277-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage277.py`,
`logs/phase-tmpimage277-*.log`.
