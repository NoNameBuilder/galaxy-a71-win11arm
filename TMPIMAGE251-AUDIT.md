# TMPIMAGE251 audit — `tmp/phase-*` census #251 (REPORT ONLY)
Lane TMPIMAGE251. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage251/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage251-*.log`.
Harness: `scripts/test-tmpimage251.py`.
Sources read: `TMPIMAGE250-AUDIT.md` (30 dirs excl. own scan, 6 nonzero
  7620692 B depth≤2 / 1366767716 B du, 24 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 10.123h /
  drivers2 11.627h / pack10 10.127h remaining then at
  2026-12-12T10:19:13+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS240-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 37850 at probe below, logs 6, scratch True).
Primary evidence: `logs/phase-tmpimage251-census.log` (probe
  2026-12-12T10:21:45+02:00, cutoff 2026-12-11T10:21:45+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
  logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status187 audit ABSENT logs 2 scratch True;
release213 audit PRESENT 29597 logs 1 scratch True;
hangsynth172 audit ABSENT logs 5 scratch False;
health231 audit PRESENT 16701 logs 16 scratch True;
assets240 audit PRESENT 37850 logs 6 scratch True;
pitgate41 audit PRESENT 9312 logs 6 scratch False;
push284 audit ABSENT logs 5 scratch True;
tmpimage251 audit ABSENT logs 1 scratch True;
tmpimage250 audit PRESENT 20811 logs 6 scratch False;
status186 audit PRESENT 53084 logs 6 scratch False;
release212 audit PRESENT 29838 logs 5 scratch False;
health230 audit PRESENT 14827 logs 19 scratch False;
assets239 audit PRESENT 36993 logs 10 scratch False.
ACTIVE_NAMES phase-assets240 phase-hangsynth172 phase-health231 phase-pitgate41 phase-push284 phase-release213 phase-status187 phase-tmpimage251.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 5 of 7 briefed slots excl. own (phase-assets240, phase-health231, phase-push284, phase-release213, phase-status187 present; phase-hangsynth172, phase-pitgate41 no dir at snapshot).
Own `phase-tmpimage251` excluded from counts.
Churn TMPIMAGE250 probe (2026-12-12T10:19:13+02:00) -> this probe scan (2026-12-12T10:21:45+02:00):
`phase-hangsynth172`, `phase-health230`, `phase-release212` dirs gone vs TMPIMAGE250 census scan;
`phase-assets240`, `phase-health231`, `phase-release213`, `phase-status187` dirs new at census snapshot scan vs TMPIMAGE250 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS240 audit PRESENT 37850 at probe (logs 6, scratch True; snapshot only, may churn after probe).
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 31 -> 31 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 7288918016 at probe
(census log). TMPIMAGE250 probe token 7300665344.
Arithmetic: 7288918016-7300665344=-11747328
Arithmetic: 7288659968-7300276224=-11616256
Arithmetic: 7288918016-7300276224=-11358208
Arithmetic: 7288659968-7300665344=-12005376
Arithmetic: 7651986-7620692=31294
Arithmetic: 1366799010-1366767716=31294
Arithmetic: 1367121841-1367090547=31294
Arithmetic: 31-30=1
Arithmetic: 6-6=0
Arithmetic: 25-24=1
Arithmetic: 31692-398=31294
Arithmetic: 430722241+929689528=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 11997+1668659+31692+5154+117808+5816676=7651986
Arithmetic: 430722241+929689528+31692+5154+117808+6232587=1366799010
Arithmetic: 1366799010+322831=1367121841
Live free vs TMPIMAGE250 probe by -11747328 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7288918016 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7651986
- NONZERO_TOTAL_BYTES_DU 1366799010
- ALL_PHASE_DU_TOTAL 1367121841
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7288918016
- DF_FREE_END 7288659968

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-250 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage251` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status187/release213/hangsynth172/health231/assets240/pitgate41/push284 + own — tmp/phase-status187 tmp/phase-release213 tmp/phase-hangsynth172 tmp/phase-health231 tmp/phase-assets240 tmp/phase-pitgate41 tmp/phase-push284 tmp/phase-tmpimage251 — 5 of 7 briefed present at snapshot scan: assets240, health231, push284, release213, status187);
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

## Delta vs TMPIMAGE250

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE250:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE250 census scan: `phase-hangsynth172`, `phase-health230`, `phase-release212`.
New at census snapshot scan: `phase-assets240`, `phase-health231`, `phase-release213`, `phase-status187`.
Phase dirs excl. own 30 -> 31 (+1; +4 new (assets240, health231, release213, status187) -3 gone (hangsynth172, health230, release212) = +1; scan snapshot 31, census end 31).
Depth≤2 nonzero total 7620692 -> 7651986 (+31294; new nonzero +31692 (assets240),
gone nonzero -398 (health230),
new zero +3 dirs (health231, release213, status187),
gone zero -2 dirs (hangsynth172, release212; net zero +1, net nonzero 0),
guard/ipa/muperfect delta 0,
net +31294).
DU nonzero total 1366767716 -> 1366799010 (+31294). All-phase du
total 1367090547 -> 1367121841 (+31294). Zero count 24 -> 25
(depth≤2; new zero health231/release213/status187, new nonzero assets240, gone nonzero health230, gone zero hangsynth172/release212).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS240 audit PRESENT 37850 at probe (logs 6, scratch True at census snapshot); snapshot-or-absent recorded, sibling may churn after. TMPIMAGE250 audit PRESENT at probe (20811 B, logs 6, scratch False). Status187 audit ABSENT at probe; release213 PRESENT at probe; health231 PRESENT at probe, hangsynth172 ABSENT at probe; assets240 PRESENT at probe; pitgate41 PRESENT at probe; push284 ABSENT at probe. Endprobe churn 0 (31 -> 31).
Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth172, tmp/phase-pitgate41 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets240, tmp/phase-health231, tmp/phase-push284, tmp/phase-release213, tmp/phase-status187.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T10:21:45+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.094h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 3.162h) |
| tmp/phase-assets240 | 31692 | 31692 | 2 | 2026-12-12T10:21:35+02:00 | 2026-12-12T10:21:35+02:00 | ACTIVE briefed nonzero (<24h, 0.003h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.463h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.711h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.399h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 11.585h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 10.081h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.369h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.369h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.368h) |
| tmp/phase-health231 | 0 | 0 | 0 | 2026-12-12T10:20:55+02:00 | 2026-12-12T10:20:55+02:00 | ZERO ACTIVE briefed (<24h, 0.014h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.368h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 14.650h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.362h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.363h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 11.362h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 10.085h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.015h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.913h) |
| tmp/phase-push284 | 5154 | 5154 | 2 | 2026-12-12T10:19:13+02:00 | 2026-12-12T10:19:13+02:00 | ACTIVE briefed nonzero (<24h, 0.042h) |
| tmp/phase-release213 | 0 | 0 | 0 | 2026-12-12T10:21:08+02:00 | 2026-12-12T10:21:08+02:00 | ZERO ACTIVE briefed (<24h, 0.010h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.314h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.314h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.313h) |
| tmp/phase-status187 | 0 | 0 | 0 | 2026-12-12T10:19:58+02:00 | 2026-12-12T10:19:58+02:00 | ZERO ACTIVE briefed (<24h, 0.030h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.313h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.526h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.913h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.013h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.323h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth172, tmp/phase-pitgate41 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets240, tmp/phase-health231, tmp/phase-push284, tmp/phase-release213, tmp/phase-status187.
Endprobe churn: scan 31 -> census end 31 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS240 sibling audit PRESENT 37850 at probe (logs 6, scratch True at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
 5 of 7 briefed slots excl. own at snapshot scan; census end 31 excl. own).
Nonzero depth≤2 total 7651986 B; nonzero `du -sb` total
1366799010 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367121841 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (15.272h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (14.650h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(12.415h old); touch newest 2026-12-11T19:50:13+02:00 (14.526h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T10:21:45+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE250/TMPIMAGE249/TMPRECLAIM1, re-timed live
at probe 2026-12-12T10:21:45+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE250 tokens
(untouched vs TMPIMAGE250); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 10.081 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 11.585 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 10.085 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T10:21:45+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 10.081h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 11.585h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 10.085h remaining). Live depth≤2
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
status187/release213/hangsynth172/health231/assets240/pitgate41/push284/tmpimage251 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE250 hours 10.123/11.627/10.127 at its probe, TMPIMAGE249 hours 10.144/11.649/10.148 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage251.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7651986,
NONZERO_TOTAL_BYTES_DU 1366799010, ALL_PHASE_DU_TOTAL 1367121841,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 10.081/11.585/10.085,
prior 10.123/11.627/10.127,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status187
tmp/phase-release213 tmp/phase-hangsynth172
tmp/phase-health231 tmp/phase-assets240
tmp/phase-pitgate41 tmp/phase-push284
tmp/phase-tmpimage251
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7651986-7620692=31294,
1366799010-1366767716=31294, 1367121841-1367090547=31294,
31-30=1, 6-6=0, 25-24=1,
7288918016, 7300665344, 7288659968, 7300276224,
-11747328, -11616256, -11358208, -12005376, 31294, 31692, 398, 5154, 37850, 29597, 16701, 9312, 20811, 53084, 29838, 14827, 36993, 15.272, 14.650, 14.526, 12.415,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage251-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage251/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage251-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage251-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage251-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage251-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage251.py`,
`logs/phase-tmpimage251-*.log`.
