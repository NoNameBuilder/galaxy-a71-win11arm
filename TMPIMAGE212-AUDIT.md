# TMPIMAGE212 audit — `tmp/phase-*` census #212 (REPORT ONLY)
Lane TMPIMAGE212. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage212/` (census script, removed
at end, verified absent).
Logs: `logs/phase-tmpimage212-*.log`.
Harness: `scripts/test-tmpimage212.py`.
Sources read: `TMPIMAGE211-AUDIT.md` (30 dirs excl. own, 6 nonzero
 7624966 B depth≤2 / 1366771990 B du, 24 zero, stale 0,
 stockxbl keeper 4194304 B; HOLD trio fd10 11.793h /
 drivers2 13.297h / pack10 11.797h remaining then at
 2026-12-12T08:39:03+02:00 probe, crossings TODAY
 2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
 drivers2 / 2026-12-12T20:26:51+02:00 pack10,
 conditional 1366644356 B), `ASSETS204-AUDIT.md` sibling
 snapshot-or-absent (PRESENT 26848 at probe below).
Primary evidence: `logs/phase-tmpimage212-census.log` (probe
 2026-12-12T08:40:46+02:00, cutoff 2026-12-11T08:40:46+02:00;
 end listdir re-check in same log 2026-12-12T08:40:47+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status163 audit ABSENT logs 0 scratch PRESENT;
release180 audit PRESENT 29818 logs 1 scratch PRESENT;
hangsynth148 audit ABSENT logs 0 scratch PRESENT;
health196 audit PRESENT 23691 logs 16 scratch PRESENT;
assets204 audit PRESENT 26848 logs 3 scratch PRESENT;
phoneready36 audit PRESENT 11650 logs 7 scratch ABSENT;
push256 audit ABSENT logs 6 scratch PRESENT;
tmpimage212 audit ABSENT logs 1 scratch PRESENT;
tmpimage211 audit PRESENT 20310 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status163 phase-release180 phase-hangsynth148 phase-health196 phase-assets204 phase-phoneready36 phase-push256 phase-tmpimage212.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 6 of 7 briefed slots excl. own (status163, release180, hangsynth148, health196, assets204, push256 present; phoneready36 no dir at snapshot).
Own `phase-tmpimage212` excluded from counts.
Churn TMPIMAGE211 probe (2026-12-12T08:39:03+02:00) -> this probe scan (2026-12-12T08:40:46+02:00):
`phase-status162` dir gone vs TMPIMAGE211 census;
`phase-assets204`, `phase-health196`, `phase-status163` dirs new at census snapshot vs TMPIMAGE211 census;
guard trio + ipa + muperfect unchanged;
ASSETS204 audit PRESENT 26848 at probe (logs 3, scratch PRESENT) and at endprobe (PRESENT 26848, logs 3, scratch PRESENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T08:40:46+02:00 -> 2026-12-12T08:40:47+02:00: dir list 32 -> 32 excl. own (+0, listdir only, no sizes);
sibling snapshots probe vs endprobe identical.
Endprobe siblings: status163 audit ABSENT logs 0 scratch PRESENT; release180 audit PRESENT 29818 logs 1 scratch PRESENT; hangsynth148 audit ABSENT logs 0 scratch PRESENT; health196 audit PRESENT 23691 logs 16 scratch PRESENT; assets204 audit PRESENT 26848 logs 3 scratch PRESENT; phoneready36 audit PRESENT 11650 logs 7 scratch ABSENT; push256 audit ABSENT logs 6 scratch PRESENT; tmpimage212 audit ABSENT logs 1 scratch PRESENT; tmpimage211 audit PRESENT 20310 logs 6 scratch ABSENT.
Disk watch: census-live DF_FREE_LIVE 7554625536 at probe
(census log). TMPIMAGE211 probe token 7560396800.
Arithmetic: 7554625536-7560396800=-5771264
Arithmetic: 7682432-7624966=57466
Arithmetic: 1366829456-1366771990=57466
Arithmetic: 1367152287-1367094821=57466
Arithmetic: 32-30=2
Arithmetic: 7-6=1
Arithmetic: 25-24=1
Arithmetic: 7624966-6867-2959+3969+3479+59844=7682432
Arithmetic: -6867-2959+3969+3479+59844=57466
Arithmetic: 6867+2959=9826
Arithmetic: 11997+1668659+117808+5816676+3969+3479+59844=7682432
Arithmetic: 430722241+929689528+117808+6232587+3969+3479+59844=1366829456
Arithmetic: 1366829456+322831=1367152287
Live free vs TMPIMAGE211 probe by -5771264 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7554625536 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 32
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7682432
- NONZERO_TOTAL_BYTES_DU 1366829456
- ALL_PHASE_DU_TOTAL 1367152287
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7554625536

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-211 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2, and briefed present status163/release180/health196 zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage212` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status163/release180/hangsynth148/health196/assets204/phoneready36/push256 + own — status163/release180/hangsynth148/health196/assets204/push256 present, phoneready36 no dir at snapshot);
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

## Delta vs TMPIMAGE211

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE211:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE211 census scan: `phase-status162`.
New at census snapshot scan: `phase-assets204`, `phase-health196`, `phase-status163`.
Changed continuing: `phase-hangsynth148` 0 -> 59844 (+59844, was ZERO in TMPIMAGE211),
`phase-push256` 2959 -> 3969 (+1010),
guard/ipa/muperfect delta 0.
Phase dirs excl. own 30 -> 32 (+2; +3 new (assets204, health196, status163) -1 gone (status162) = +2; scan snapshot 32, endprobe 32).
Depth≤2 nonzero total 7624966 -> 7682432 (+57466; gone nonzero -6867 (status162),
new/changed nonzero +67292 (assets204 3479, hangsynth148 59844, push256 delta +1010; gross new nonzero tokens 3479+59844+3969=67292),
gone zero 0 dirs,
new zero +2 dirs (health196, status163),
hangsynth148 zero->nonzero conversion (+1 nonzero, -1 zero),
guard/ipa/muperfect delta 0,
net +57466).
Arithmetic: 7682432-7624966=57466
Arithmetic: 1366829456-1366771990=57466
Arithmetic: 1367152287-1367094821=57466
Arithmetic: 32-30=2
Arithmetic: 7-6=1
Arithmetic: 25-24=1
Arithmetic: 7624966-6867-2959+3969+3479+59844=7682432
DU nonzero total 1366771990 -> 1366829456 (+57466). All-phase du
total 1367094821 -> 1367152287 (+57466). Zero count 24 -> 25
(depth≤2; new zero health196/status163, hangsynth148 zero->nonzero, gone nonzero status162, new nonzero assets204).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS204 audit PRESENT 26848 at probe and at endprobe, scratch PRESENT at both census snapshots; snapshot values above govern. TMPIMAGE211 audit PRESENT at probe (20310 B, logs 6, scratch ABSENT). Release180 audit PRESENT 29818 at probe (was 29985 at TMPIMAGE211 probe).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T08:40:46+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.411h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.479h) |
| tmp/phase-assets204 | 3479 | 3479 | 1 | 2026-12-12T08:39:54+02:00 | 2026-12-12T08:39:54+02:00 | ACTIVE briefed (<24h, 0.014h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.780h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.028h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.716h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.268h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 11.764h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.686h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.686h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.685h) |
| tmp/phase-hangsynth148 | 59844 | 59844 | 2 | 2026-12-12T08:40:01+02:00 | 2026-12-12T08:40:01+02:00 | ACTIVE briefed (<24h, 0.013h) |
| tmp/phase-health196 | 0 | 0 | 0 | 2026-12-12T08:39:44+02:00 | 2026-12-12T08:39:44+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.017h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.685h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.967h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.679h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.680h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.679h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 11.768h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.332h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.230h) |
| tmp/phase-push256 | 3969 | 3969 | 7 | 2026-12-12T08:39:57+02:00 | 2026-12-12T08:39:59+02:00 | ACTIVE briefed (<24h, 0.013h) |
| tmp/phase-release180 | 0 | 0 | 0 | 2026-12-12T08:38:54+02:00 | 2026-12-12T08:38:54+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.031h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.631h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.631h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.630h) |
| tmp/phase-status163 | 0 | 0 | 0 | 2026-12-12T08:39:57+02:00 | 2026-12-12T08:39:57+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.014h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.630h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.843h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.230h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.330h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.640h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-phoneready36 no dir at snapshot scan.
Endprobe churn: +0 32 -> 32 excl. own (listdir only); sibling snapshots probe vs endprobe identical.
ASSETS204 sibling audit PRESENT 26848 at probe and at endprobe (logs 3, scratch PRESENT at both census snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 32 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
 6 of 7 briefed slots excl. own at snapshot scan; endprobe 32 excl. own).
Nonzero depth≤2 total 7682432 B; nonzero `du -sb` total
1366829456 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367152287 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (13.589h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.967h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(10.732h old); touch newest 2026-12-11T19:50:13+02:00 (12.843h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:40:46+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE211/TMPIMAGE210/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:40:46+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE211 tokens
(untouched vs TMPIMAGE211); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 11.764 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.268 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 11.768 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:40:46+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 11.764h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.268h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 11.768h remaining). Live depth≤2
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
status163/release180/hangsynth148/health196/assets204/phoneready36/push256/tmpimage212 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE211 hours 11.793/13.297/11.797 at its probe, TMPIMAGE210 hours 11.828/13.332/11.832 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage212.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 32, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7682432,
NONZERO_TOTAL_BYTES_DU 1366829456, ALL_PHASE_DU_TOTAL 1367152287,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 11.764/13.268/11.768,
prior 11.793/13.297/11.797,
prior 11.828/13.332/11.832,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status163
tmp/phase-release180 tmp/phase-hangsynth148
tmp/phase-health196 tmp/phase-assets204
tmp/phase-phoneready36 tmp/phase-push256
tmp/phase-tmpimage212
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/phase-status162
tmp/stockxbl/xbl.elf,
delta arithmetic 7682432-7624966=57466,
1366829456-1366771990=57466, 1367152287-1367094821=57466,
32-30=2, 7-6=1, 25-24=1,
7554625536, 7560396800,
-5771264, 57466, 13.589, 12.967, 12.843, 10.732,
26848, 23691, 11650, 29985, 29818, 20310, 6867,
67292, 9826, 59844, 3969, 3479,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage212-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage212/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage212-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage212-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage212-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage212-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage212.py`,
`logs/phase-tmpimage212-*.log`.
