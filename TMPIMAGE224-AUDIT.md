# TMPIMAGE224 audit — `tmp/phase-*` census #224 (REPORT ONLY)
Lane TMPIMAGE224. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage224/` (census script, removed
at end, verified absent).
Logs: `logs/phase-tmpimage224-*.log`.
Harness: `scripts/test-tmpimage224.py`.
Sources read: `TMPIMAGE223-AUDIT.md` (31 dirs excl. own scan, 6 nonzero
 7657988 B depth≤2 / 1366805012 B du, 25 zero, stale 0,
 stockxbl keeper 4194304 B; HOLD trio fd10 11.413h /
 drivers2 12.917h / pack10 11.417h remaining then at
 2026-12-12T09:01:50+02:00 probe, crossings TODAY
 2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
 drivers2 / 2026-12-12T20:26:51+02:00 pack10,
 conditional 1366644356 B), `ASSETS214-AUDIT.md` sibling
 snapshot-or-absent (PRESENT 30142 B at probe below, logs 5, scratch PRESENT).
Primary evidence: `logs/phase-tmpimage224-census.log` (probe
 2026-12-12T09:03:45+02:00, cutoff 2026-12-11T09:03:45+02:00;
 end listdir re-check in same log 2026-12-12T09:03:46+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status172 audit ABSENT logs 1 scratch PRESENT;
release191 audit ABSENT logs 0 scratch ABSENT;
hangsynth155 audit ABSENT logs 3 scratch ABSENT;
shafix87 audit PRESENT 3962 logs 6 scratch ABSENT;
assets214 audit PRESENT 30142 logs 5 scratch PRESENT;
stockready41 audit PRESENT 10772 logs 6 scratch ABSENT;
push264 audit PRESENT 4155 logs 6 scratch ABSENT;
tmpimage224 audit ABSENT logs 1 scratch PRESENT;
tmpimage223 audit PRESENT 21219 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status172 phase-release191 phase-hangsynth155 phase-shafix87 phase-assets214 phase-stockready41 phase-push264 phase-tmpimage224.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 2 of 7 briefed slots excl. own (phase-status172, phase-assets214 present; phase-hangsynth155, phase-release191, phase-shafix87, phase-stockready41, phase-push264 no dir at snapshot).
Own `phase-tmpimage224` excluded from counts.
Churn TMPIMAGE223 probe (2026-12-12T09:01:50+02:00) -> this probe scan (2026-12-12T09:03:45+02:00):
`phase-hangsynth155`, `phase-health205`, `phase-phoneready38`, `phase-release190`, `phase-status171` dirs gone vs TMPIMAGE223 census;
`phase-assets214`, `phase-status172` dirs new at census snapshot scan vs TMPIMAGE223 census (next-generation/concurrent lanes);
guard trio + ipa + muperfect unchanged;
ASSETS214 audit PRESENT 30142 B at probe (logs 5, scratch PRESENT); snapshot-or-absent, may churn after probe — snapshot only.
Pre-scan volatile note: a listdir seconds before scan showed phase-hangsynth155, phase-shafix87, phase-push264 dirs present; absent by scan — churn volatile, census scan snapshot governs.
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T09:03:45+02:00 -> 2026-12-12T09:03:46+02:00: dir list 28 -> 28 excl. own (0, listdir only, no sizes; none added/removed);
sibling snapshots probe vs endprobe identical.
Endprobe siblings: status172 audit ABSENT logs 1 scratch PRESENT; release191 audit ABSENT logs 0 scratch ABSENT; hangsynth155 audit ABSENT logs 3 scratch ABSENT; shafix87 audit PRESENT 3962 logs 6 scratch ABSENT; assets214 audit PRESENT 30142 logs 5 scratch PRESENT; stockready41 audit PRESENT 10772 logs 6 scratch ABSENT; push264 audit PRESENT 4155 logs 6 scratch ABSENT; tmpimage224 audit ABSENT logs 1 scratch PRESENT; tmpimage223 audit PRESENT 21219 logs 6 scratch ABSENT.
Disk watch: census-live DF_FREE_LIVE 7490752512 at probe
(census log). TMPIMAGE223 probe token 7488983040.
Arithmetic: 7490752512-7488983040=1769472
Arithmetic: 7657084-7657988=-904
Arithmetic: 1366804108-1366805012=-904
Arithmetic: 1367126939-1367127843=-904
Arithmetic: 28-31=-3
Arithmetic: 6-6=0
Arithmetic: 22-25=-3
Arithmetic: 35799+6145=41944
Arithmetic: 37252+5596=42848
Arithmetic: 41944-42848=-904
Arithmetic: 7657988-37252-5596+35799+6145=7657084
Arithmetic: 11997+1668659+117808+5816676+35799+6145=7657084
Arithmetic: 430722241+929689528+117808+6232587+35799+6145=1366804108
Arithmetic: 1366804108+322831=1367126939
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE223 probe by 1769472 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7490752512 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7657084
- NONZERO_TOTAL_BYTES_DU 1366804108
- ALL_PHASE_DU_TOTAL 1367126939
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7490752512
- DF_FREE_END 7490752512

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-223 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage224` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status172/release191/hangsynth155/shafix87/assets214/stockready41/push264 + own — tmp/phase-status172 tmp/phase-release191 tmp/phase-hangsynth155 tmp/phase-shafix87 tmp/phase-assets214 tmp/phase-stockready41 tmp/phase-push264 tmp/phase-tmpimage224 — 2 of 7 briefed present at snapshot scan: status172, assets214);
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

## Delta vs TMPIMAGE223

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE223:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE223 census scan: `phase-hangsynth155`, `phase-health205`, `phase-phoneready38`, `phase-release190`, `phase-status171`.
New at census snapshot scan: `phase-assets214`, `phase-status172`.
Phase dirs excl. own 31 -> 28 (-3; +2 new (assets214, status172) -5 gone (hangsynth155, health205, phoneready38, release190, status171) = -3; scan snapshot 28, endprobe 28).
Depth≤2 nonzero total 7657988 -> 7657084 (-904; new nonzero +41944 (assets214 35799, status172 6145),
gone nonzero -42848 (hangsynth155 37252, status171 5596),
gone zero -3 dirs (health205, phoneready38, release190),
new zero +0 dirs,
guard/ipa/muperfect delta 0,
net -904).
Arithmetic: 7657084-7657988=-904
Arithmetic: 1366804108-1366805012=-904
Arithmetic: 1367126939-1367127843=-904
Arithmetic: 28-31=-3
Arithmetic: 6-6=0
Arithmetic: 22-25=-3
Arithmetic: 35799+6145=41944
Arithmetic: 37252+5596=42848
Arithmetic: 41944-42848=-904
DU nonzero total 1366805012 -> 1366804108 (-904). All-phase du
total 1367127843 -> 1367126939 (-904). Zero count 25 -> 22
(depth≤2; gone zero health205/phoneready38/release190, gone nonzero hangsynth155/status171, new zero none, new nonzero assets214/status172).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS214 audit PRESENT 30142 B at probe, scratch PRESENT at both census snapshots; snapshot-or-absent recorded, sibling may churn after. TMPIMAGE223 audit PRESENT at probe (21219 B, logs 6, scratch ABSENT). Status172 audit ABSENT, release191 ABSENT, hangsynth155 ABSENT, shafix87 PRESENT 3962, stockready41 PRESENT 10772, push264 PRESENT 4155 at probe. No endprobe-added dirs this lane (28 -> 28).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T09:03:45+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.794h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.862h) |
| tmp/phase-assets214 | 35799 | 35799 | 2 | 2026-12-12T09:03:45+02:00 | 2026-12-12T09:03:45+02:00 | ACTIVE briefed nonzero depth≤2 (<24h, 0.000h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.163h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.411h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.100h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 12.885h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 11.381h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.069h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.069h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.068h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.068h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 13.350h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.062h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.063h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 10.062h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 11.385h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.715h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.613h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.014h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.014h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.013h) |
| tmp/phase-status172 | 6145 | 6145 | 1 | 2026-12-12T09:03:12+02:00 | 2026-12-12T09:03:12+02:00 | ACTIVE briefed nonzero depth≤2 (<24h, 0.009h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.013h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.226h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.613h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.713h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.023h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth155, tmp/phase-release191, tmp/phase-shafix87, tmp/phase-stockready41, tmp/phase-push264 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status172, tmp/phase-assets214.
Endprobe churn: 0 28 -> 28 excl. own (listdir only, none added/removed, no sizes); sibling snapshots probe vs endprobe identical.
ASSETS214 sibling audit PRESENT 30142 B at probe (logs 5, scratch PRESENT at both census snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
 2 of 7 briefed slots excl. own at snapshot scan; endprobe 28 excl. own).
Nonzero depth≤2 total 7657084 B; nonzero `du -sb` total
1366804108 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367126939 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (13.972h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (13.350h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(11.115h old); touch newest 2026-12-11T19:50:13+02:00 (13.226h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T09:03:45+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE223/TMPIMAGE222/TMPRECLAIM1, re-timed live
at probe 2026-12-12T09:03:45+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE223 tokens
(untouched vs TMPIMAGE223); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 11.381 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 12.885 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 11.385 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T09:03:45+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 11.381h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 12.885h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 11.385h remaining). Live depth≤2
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
status172/release191/hangsynth155/shafix87/assets214/stockready41/push264/tmpimage224 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE223 hours 11.413/12.917/11.417 at its probe, TMPIMAGE222 hours 11.445/12.949/11.448 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage224.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7657084,
NONZERO_TOTAL_BYTES_DU 1366804108, ALL_PHASE_DU_TOTAL 1367126939,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 11.381/12.885/11.385,
prior 11.413/12.917/11.417,
prior2 11.445/12.949/11.448,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status172
tmp/phase-release191 tmp/phase-hangsynth155
tmp/phase-shafix87 tmp/phase-assets214
tmp/phase-stockready41 tmp/phase-push264
tmp/phase-tmpimage224
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health205 tmp/phase-phoneready38
tmp/phase-release190 tmp/phase-status171
tmp/stockxbl/xbl.elf,
delta arithmetic 7657084-7657988=-904,
1366804108-1366805012=-904, 1367126939-1367127843=-904,
28-31=-3, 6-6=0, 22-25=-3,
7490752512, 7488983040,
1769472, 41944, 42848, -904, 13.972, 13.350, 13.226, 11.115,
30142, 3962, 10772, 4155, 21219, 35799, 6145,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage224-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage224/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage224-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage224-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage224-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage224-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage224.py`,
`logs/phase-tmpimage224-*.log`.
