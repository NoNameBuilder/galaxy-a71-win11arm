# TMPIMAGE264 audit — `tmp/phase-*` census #264 (REPORT ONLY)
Lane TMPIMAGE264. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage264/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage264-*.log`.
Harness: `scripts/test-tmpimage264.py`.
Sources read: `TMPIMAGE263-AUDIT.md` (29 dirs excl. own scan, 6 nonzero
  7629922 B depth≤2 / 1366776946 B du, 23 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 9.696h /
  drivers2 11.201h / pack10 9.700h remaining then at
  2026-12-12T10:44:49+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS252-AUDIT.md` sibling
  snapshot-or-absent (PRESENT at probe below, logs 4, scratch True).
Primary evidence: `logs/phase-tmpimage264-census.log` (probe
  2026-12-12T10:46:40+02:00, cutoff 2026-12-11T10:46:40+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
  logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status194 audit PRESENT 60934 logs 0 scratch True;
release225 audit PRESENT 31120 logs 3 scratch False;
hangsynth180 audit ABSENT logs 0 scratch True;
health242 audit PRESENT 14994 logs 19 scratch False;
assets252 audit PRESENT 17509 logs 4 scratch True;
pitgate44 audit PRESENT 9480 logs 6 scratch False;
push292 audit ABSENT logs 1 scratch True;
tmpimage264 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-assets252 phase-hangsynth180 phase-health242 phase-pitgate44 phase-push292 phase-release225 phase-status194 phase-tmpimage264.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 4 of 7 briefed slots excl. own (phase-assets252, phase-hangsynth180, phase-push292, phase-status194 present; phase-release225, phase-health242, phase-pitgate44 no dir at snapshot).
Own `phase-tmpimage264` excluded from counts.
Churn TMPIMAGE263 probe (2026-12-12T10:44:49+02:00) -> this probe scan (2026-12-12T10:46:40+02:00):
`phase-assets252`, `phase-hangsynth180`, `phase-push292`, `phase-status194` dirs new at census snapshot scan vs TMPIMAGE263 census scan;
`phase-assets251`, `phase-push291`, `phase-stocksess48` dirs gone vs TMPIMAGE263 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS252 audit PRESENT at probe (17509, logs 4, scratch True); sibling snapshot-or-absent recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 30 -> 30 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 7042039808 at probe
(census log). TMPIMAGE263 probe token 7048478720.
Arithmetic: 7635145-7629922=5223
Arithmetic: 1366782169-1366776946=5223
Arithmetic: 1367105000-1367099777=5223
Arithmetic: 30-29=1
Arithmetic: 7-6=1
Arithmetic: 23-23=0
Arithmetic: 5223-0=5223
Arithmetic: 1668659+11997+5816676+117808+3422+12715+3868=7635145
Arithmetic: 430722241+929689528+6232587+117808+3422+12715+3868=1366782169
Arithmetic: 1366782169+322831=1367105000
Arithmetic: 3422+12715+3868=20005
Arithmetic: 3276+11506=14782
Arithmetic: 20005-14782=5223
Arithmetic: 7042039808-7048478720=-6438912
Arithmetic: 7042031616-7042039808=-8192
Arithmetic: 7042039808-7044997120=-2957312
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE263 probe by -6438912 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7042039808 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7635145
- NONZERO_TOTAL_BYTES_DU 1366782169
- ALL_PHASE_DU_TOTAL 1367105000
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7042039808
- DF_FREE_END 7042031616

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-263 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage264` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status194/release225/hangsynth180/health242/assets252/pitgate44/push292 + own — tmp/phase-status194 tmp/phase-release225 tmp/phase-hangsynth180 tmp/phase-health242 tmp/phase-assets252 tmp/phase-pitgate44 tmp/phase-push292 tmp/phase-tmpimage264 — 4 of 7 briefed present at snapshot scan: assets252, hangsynth180, push292, status194);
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

## Delta vs TMPIMAGE263

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE263:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets252` (3422 nonzero), `phase-hangsynth180` (12715 nonzero), `phase-push292` (3868 nonzero), `phase-status194` (0 zero). Gone vs TMPIMAGE263 census scan: `phase-assets251` (3276 nonzero), `phase-push291` (11506 nonzero), `phase-stocksess48` (0 zero).
Phase dirs excl. own 29 -> 30 (+1; +4 new (assets252, hangsynth180, push292, status194) -3 gone (assets251, push291, stocksess48) = +1; scan snapshot 30, census end 30).
Depth≤2 nonzero total 7629922 -> 7635145 (+5223; assets252 0 -> 3422 (+3422),
hangsynth180 0 -> 12715 (+12715),
push292 0 -> 3868 (+3868),
gone assets251 -3276, push291 -11506, stocksess48 -0,
new zero +1 dir (status194), new nonzero +3 dir (assets252, hangsynth180, push292),
gone zero -1 dir, gone nonzero -2 dir, net zero 0, net nonzero +1,
guard/ipa/muperfect delta 0,
net +5223).
DU nonzero total 1366776946 -> 1366782169 (+5223). All-phase du
total 1367099777 -> 1367105000 (+5223). Zero count 23 -> 23
(depth≤2; new zero status194, gone zero stocksess48, assets252/hangsynth180/push292 new nonzero, gone nonzero assets251/push291).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS252 audit PRESENT at probe (17509, logs 4, scratch True at census snapshot); snapshot-or-absent recorded, sibling may churn after. TMPIMAGE263 audit PRESENT (see prior census). Status194 audit PRESENT at probe (60934, logs 0, scratch True); release225 PRESENT at probe (31120, logs 3, scratch False); hangsynth180 ABSENT at probe (logs 0, scratch True); health242 PRESENT at probe (14994, logs 19, scratch False), assets252 PRESENT at probe (17509, logs 4, scratch True); pitgate44 PRESENT at probe (9480, logs 6, scratch False); push292 ABSENT at probe (logs 1, scratch True). Endprobe churn 0 (30 -> 30).
Briefed-ACTIVE absent dirs at scan: tmp/phase-release225, tmp/phase-health242, tmp/phase-pitgate44 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets252, tmp/phase-hangsynth180, tmp/phase-push292, tmp/phase-status194.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T10:46:40+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.509h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 3.578h) |
| tmp/phase-assets252 | 3422 | 3422 | 1 | 2026-12-12T10:45:46+02:00 | 2026-12-12T10:45:46+02:00 | ACTIVE briefed (<24h, 0.015h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.879h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.126h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.815h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 11.170h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 9.666h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.785h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.784h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.783h) |
| tmp/phase-hangsynth180 | 12715 | 12715 | 4 | 2026-12-12T10:46:07+02:00 | 2026-12-12T10:46:07+02:00 | ACTIVE briefed (<24h, 0.009h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.783h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 15.065h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.777h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.779h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 11.777h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 9.670h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.430h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.328h) |
| tmp/phase-push292 | 3868 | 3868 | 3 | 2026-12-12T10:46:12+02:00 | 2026-12-12T10:46:12+02:00 | ACTIVE briefed (<24h, 0.008h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.729h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.729h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.729h) |
| tmp/phase-status194 | 0 | 0 | 0 | 2026-12-12T10:44:52+02:00 | 2026-12-12T10:44:52+02:00 | ZERO (ACTIVE briefed <24h, 0.030h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.728h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.941h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.328h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.429h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.738h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release225, tmp/phase-health242, tmp/phase-pitgate44 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets252, tmp/phase-hangsynth180, tmp/phase-push292, tmp/phase-status194.
Endprobe churn: scan 30 -> census end 30 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS252 sibling audit PRESENT at probe (17509, logs 4, scratch True at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
 4 of 7 briefed slots excl. own at snapshot scan; census end 30 excl. own).
Nonzero depth≤2 total 7635145 B; nonzero `du -sb` total
1366782169 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367105000 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (15.687h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (15.065h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(12.830h old); touch newest 2026-12-11T19:50:13+02:00 (14.941h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T10:46:40+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE263/TMPIMAGE262/TMPRECLAIM1, re-timed live
at probe 2026-12-12T10:46:40+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE263 tokens
(untouched vs TMPIMAGE263); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 9.666 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 11.170 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 9.670 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T10:46:40+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 9.666h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 11.170h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 9.670h remaining). Live depth≤2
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
status194/release225/hangsynth180/health242/assets252/pitgate44/push292/tmpimage264 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE263 hours 9.696/11.201/9.700 at its probe, TMPIMAGE262 hours 9.728/11.232/9.732 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage264.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7635145,
NONZERO_TOTAL_BYTES_DU 1366782169, ALL_PHASE_DU_TOTAL 1367105000,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 9.666/11.170/9.670,
prior 9.696/11.201/9.700,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status194
tmp/phase-release225 tmp/phase-hangsynth180
tmp/phase-health242 tmp/phase-assets252
tmp/phase-pitgate44 tmp/phase-push292
tmp/phase-tmpimage264
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7635145-7629922=5223,
1366782169-1366776946=5223, 1367105000-1367099777=5223,
30-29=1, 7-6=1, 23-23=0,
7042039808, 7048478720,
-6438912, -8192, -2957312, 5223,
60934, 31120, 14994, 17509, 9480, 15.687, 15.065, 14.941, 12.830,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage264-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage264/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage264-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage264-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage264-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage264-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage264.py`,
`logs/phase-tmpimage264-*.log`.
