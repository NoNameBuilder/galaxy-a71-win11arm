# TMPIMAGE257 audit — `tmp/phase-*` census #257 (REPORT ONLY)
Lane TMPIMAGE257. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage257/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage257-*.log`.
Harness: `scripts/test-tmpimage257.py`.
Sources read: `TMPIMAGE256-AUDIT.md` (30 dirs excl. own scan, 5 nonzero
  7617916 B depth≤2 / 1366764940 B du, 25 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 9.908h /
  drivers2 11.412h / pack10 9.912h remaining then at
  2026-12-12T10:32:08+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS246-AUDIT.md` sibling
  snapshot-or-absent (ABSENT at probe below, logs 4, scratch True).
Primary evidence: `logs/phase-tmpimage257-census.log` (probe
  2026-12-12T10:34:39+02:00, cutoff 2026-12-11T10:34:39+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
  logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status191 audit ABSENT logs 0 scratch False;
release219 audit PRESENT 29094 logs 5 scratch False;
hangsynth177 audit ABSENT logs 1 scratch True;
health237 audit ABSENT logs 15 scratch True;
assets246 audit ABSENT logs 4 scratch True;
phoneready45 audit PRESENT 14197 logs 7 scratch False;
push289 audit ABSENT logs 0 scratch False;
tmpimage257 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status191 phase-release219 phase-hangsynth177 phase-health237 phase-assets246 phase-phoneready45 phase-push289 phase-tmpimage257.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 3 of 7 briefed slots excl. own (phase-assets246, phase-hangsynth177, phase-health237 present; phase-phoneready45, phase-push289, phase-release219, phase-status191 no dir at snapshot).
Own `phase-tmpimage257` excluded from counts.
Churn TMPIMAGE256 probe (2026-12-12T10:32:08+02:00) -> this probe scan (2026-12-12T10:34:39+02:00):
`phase-hangsynth176`, `phase-photorec43`, `phase-push288`, `phase-status190` dirs gone vs TMPIMAGE256 census scan;
`phase-assets246`, `phase-hangsynth177`, `phase-health237` dirs new at census snapshot scan vs TMPIMAGE256 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS246 audit ABSENT at probe (logs 4, scratch True); sibling snapshot-or-absent recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 29 -> 29 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 7256064000 at probe
(census log). TMPIMAGE256 probe token 7262777344.
Arithmetic: 7256064000-7262777344=-6713344
Arithmetic: 7256047616-7262367744=-6320128
Arithmetic: 7256064000-7262367744=-6303744
Arithmetic: 7256047616-7262777344=-6729728
Arithmetic: 7256064000-7256047616=16384
Arithmetic: 7621840-7617916=3924
Arithmetic: 1366768864-1366764940=3924
Arithmetic: 1367091695-1367087771=3924
Arithmetic: 29-30=-1
Arithmetic: 6-5=1
Arithmetic: 23-25=-2
Arithmetic: 2757+3943=6700
Arithmetic: 6700-2776=3924
Arithmetic: 2776-6700=-3924
Arithmetic: 1668659+11997+5816676+117808+2757+3943=7621840
Arithmetic: 430722241+929689528+6232587+117808+2757+3943=1366768864
Arithmetic: 1366768864+322831=1367091695
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE256 probe by -6713344 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7256064000 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7621840
- NONZERO_TOTAL_BYTES_DU 1366768864
- ALL_PHASE_DU_TOTAL 1367091695
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7256064000
- DF_FREE_END 7256047616

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-256 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2, and briefed-active zero dir health237).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage257` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status191/release219/hangsynth177/health237/assets246/phoneready45/push289 + own — tmp/phase-status191 tmp/phase-release219 tmp/phase-hangsynth177 tmp/phase-health237 tmp/phase-assets246 tmp/phase-phoneready45 tmp/phase-push289 tmp/phase-tmpimage257 — 3 of 7 briefed present at snapshot scan: assets246, hangsynth177, health237);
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

## Delta vs TMPIMAGE256

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE256:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE256 census scan: `phase-hangsynth176` (0 zero), `phase-photorec43` (2776 nonzero), `phase-push288` (0 zero), `phase-status190` (0 zero). New at census snapshot scan: `phase-assets246` (2757 nonzero), `phase-hangsynth177` (3943 nonzero), `phase-health237` (0 zero).
Phase dirs excl. own 30 -> 29 (-1; +3 new (assets246, hangsynth177, health237) -4 gone (hangsynth176, photorec43, push288, status190) = -1; scan snapshot 29, census end 29).
Depth≤2 nonzero total 7617916 -> 7621840 (+3924; new nonzero +6700 (assets246 2757 + hangsynth177 3943),
gone nonzero -2776 (photorec43 2776),
new zero +1 dir (health237),
gone zero -3 dirs (hangsynth176, push288, status190), new nonzero +2 nonzero (net zero -2, net nonzero +1),
guard/ipa/muperfect delta 0,
net +3924).
DU nonzero total 1366764940 -> 1366768864 (+3924). All-phase du
total 1367087771 -> 1367091695 (+3924). Zero count 25 -> 23
(depth≤2; new zero health237, new nonzero assets246/hangsynth177, gone nonzero photorec43, gone zero hangsynth176/push288/status190).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS246 audit ABSENT at probe (logs 4, scratch True at census snapshot); snapshot-or-absent recorded, sibling may churn after. TMPIMAGE256 audit PRESENT (see prior census). Status191 audit ABSENT at probe (logs 0, scratch False); release219 PRESENT at probe (29094, logs 5, scratch False); hangsynth177 ABSENT at probe (logs 1, scratch True); health237 ABSENT at probe (logs 15, scratch True), assets246 ABSENT at probe (logs 4, scratch True); phoneready45 PRESENT at probe (14197, logs 7, scratch False); push289 ABSENT at probe (logs 0, scratch False). Endprobe churn 0 (29 -> 29).
Briefed-ACTIVE absent dirs at scan: tmp/phase-phoneready45, tmp/phase-push289, tmp/phase-release219, tmp/phase-status191 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets246, tmp/phase-hangsynth177, tmp/phase-health237.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T10:34:39+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.309h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 3.377h) |
| tmp/phase-assets246 | 2757 | 2757 | 1 | 2026-12-12T10:34:04+02:00 | 2026-12-12T10:34:04+02:00 | ACTIVE briefed nonzero (<24h, 0.010h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.678h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.926h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.614h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 11.370h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 9.866h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.584h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.584h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.583h) |
| tmp/phase-hangsynth177 | 3943 | 3943 | 1 | 2026-12-12T10:33:59+02:00 | 2026-12-12T10:33:59+02:00 | ACTIVE briefed nonzero (<24h, 0.011h) |
| tmp/phase-health237 | 0 | 0 | 0 | 2026-12-12T10:34:02+02:00 | 2026-12-12T10:34:02+02:00 | ZERO ACTIVE briefed (<24h, 0.010h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.583h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 14.865h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.577h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.578h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 11.577h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 9.870h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.230h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.128h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.529h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.529h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.528h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.528h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.741h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.128h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.228h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.538h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-phoneready45, tmp/phase-push289, tmp/phase-release219, tmp/phase-status191 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets246, tmp/phase-hangsynth177, tmp/phase-health237.
Endprobe churn: scan 29 -> census end 29 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS246 sibling audit ABSENT at probe (logs 4, scratch True at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
 3 of 7 briefed slots excl. own at snapshot scan; census end 29 excl. own).
Nonzero depth≤2 total 7621840 B; nonzero `du -sb` total
1366768864 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367091695 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (15.487h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (14.865h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(12.630h old); touch newest 2026-12-11T19:50:13+02:00 (14.741h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T10:34:39+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE256/TMPIMAGE255/TMPRECLAIM1, re-timed live
at probe 2026-12-12T10:34:39+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE256 tokens
(untouched vs TMPIMAGE256); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 9.866 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 11.370 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 9.870 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T10:34:39+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 9.866h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 11.370h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 9.870h remaining). Live depth≤2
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
status191/release219/hangsynth177/health237/assets246/phoneready45/push289/tmpimage257 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE256 hours 9.908/11.412/9.912 at its probe, TMPIMAGE255 hours 9.941/11.445/9.945 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage257.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7621840,
NONZERO_TOTAL_BYTES_DU 1366768864, ALL_PHASE_DU_TOTAL 1367091695,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 9.866/11.370/9.870,
prior 9.908/11.412/9.912,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status191
tmp/phase-release219 tmp/phase-hangsynth177
tmp/phase-health237 tmp/phase-assets246
tmp/phase-phoneready45 tmp/phase-push289
tmp/phase-tmpimage257
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7621840-7617916=3924,
1366768864-1366764940=3924, 1367091695-1367087771=3924,
29-30=-1, 6-5=1, 23-25=-2,
7256064000, 7262777344, 7256047616, 7262367744,
-6713344, -6320128, -6303744, -6729728, 16384, 3924, 6700,
2757, 3943, 2776, 29094, 14197, 15.487, 14.865, 14.741, 12.630,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage257-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage257/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage257-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage257-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage257-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage257-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage257.py`,
`logs/phase-tmpimage257-*.log`.
