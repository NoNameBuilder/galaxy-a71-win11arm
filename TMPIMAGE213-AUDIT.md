# TMPIMAGE213 audit — `tmp/phase-*` census #213 (REPORT ONLY)
Lane TMPIMAGE213. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage213/` (census script, removed
at end, verified absent).
Logs: `logs/phase-tmpimage213-*.log`.
Harness: `scripts/test-tmpimage213.py`.
Sources read: `TMPIMAGE212-AUDIT.md` (32 dirs excl. own, 7 nonzero
 7682432 B depth≤2 / 1366829456 B du, 25 zero, stale 0,
 stockxbl keeper 4194304 B; HOLD trio fd10 11.764h /
 drivers2 13.268h / pack10 11.768h remaining then at
 2026-12-12T08:40:46+02:00 probe, crossings TODAY
 2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
 drivers2 / 2026-12-12T20:26:51+02:00 pack10,
 conditional 1366644356 B), `ASSETS205-AUDIT.md` sibling
 snapshot-or-absent (ABSENT at probe below).
Primary evidence: `logs/phase-tmpimage213-census.log` (probe
 2026-12-12T08:42:46+02:00, cutoff 2026-12-11T08:42:46+02:00;
 end listdir re-check in same log 2026-12-12T08:42:47+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status164 audit ABSENT logs 0 scratch ABSENT;
release181 audit PRESENT 30166 logs 1 scratch PRESENT;
hangsynth148 audit ABSENT logs 5 scratch ABSENT;
health197 audit ABSENT logs 16 scratch PRESENT;
assets205 audit ABSENT logs 3 scratch PRESENT;
stocksess37 audit ABSENT logs 2 scratch PRESENT;
push257 audit ABSENT logs 1 scratch PRESENT;
tmpimage213 audit ABSENT logs 1 scratch PRESENT;
tmpimage212 audit PRESENT 20753 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status164 phase-release181 phase-hangsynth148 phase-health197 phase-assets205 phase-stocksess37 phase-push257 phase-tmpimage213.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 5 of 7 briefed slots excl. own (release181, health197, assets205, stocksess37, push257 present; status164 and hangsynth148 no dir at snapshot).
Own `phase-tmpimage213` excluded from counts.
Churn TMPIMAGE212 probe (2026-12-12T08:40:46+02:00) -> this probe scan (2026-12-12T08:42:46+02:00):
`phase-assets204`, `phase-hangsynth148`, `phase-health196`, `phase-push256`, `phase-release180`, `phase-status163` dirs gone vs TMPIMAGE212 census;
`phase-assets205`, `phase-health197`, `phase-push257`, `phase-release181`, `phase-stocksess37` dirs new at census snapshot vs TMPIMAGE212 census;
guard trio + ipa + muperfect unchanged;
ASSETS205 audit ABSENT at probe (logs 3, scratch PRESENT) and at endprobe (ABSENT, logs 3, scratch PRESENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T08:42:46+02:00 -> 2026-12-12T08:42:47+02:00: dir list 31 -> 31 excl. own (+0, listdir only, no sizes);
sibling snapshots probe vs endprobe identical.
Endprobe siblings: status164 audit ABSENT logs 0 scratch ABSENT; release181 audit PRESENT 30166 logs 1 scratch PRESENT; hangsynth148 audit ABSENT logs 5 scratch ABSENT; health197 audit ABSENT logs 16 scratch PRESENT; assets205 audit ABSENT logs 3 scratch PRESENT; stocksess37 audit ABSENT logs 2 scratch PRESENT; push257 audit ABSENT logs 1 scratch PRESENT; tmpimage213 audit ABSENT logs 1 scratch PRESENT; tmpimage212 audit PRESENT 20753 logs 6 scratch ABSENT.
Disk watch: census-live DF_FREE_LIVE 7551410176 at probe
(census log). TMPIMAGE212 probe token 7554625536.
Arithmetic: 7551410176-7554625536=-3215360
Arithmetic: 7618389-7682432=-64043
Arithmetic: 1366765413-1366829456=-64043
Arithmetic: 1367088244-1367152287=-64043
Arithmetic: 31-32=-1
Arithmetic: 5-7=-2
Arithmetic: 26-25=1
Arithmetic: 7682432-3479-59844-3969+3249=7618389
Arithmetic: -3479-59844-3969+3249=-64043
Arithmetic: 3479+59844+3969=67292
Arithmetic: 11997+1668659+117808+5816676+3249=7618389
Arithmetic: 430722241+929689528+117808+6232587+3249=1366765413
Arithmetic: 1366765413+322831=1367088244
Live free vs TMPIMAGE212 probe by -3215360 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7551410176 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 26
- NONZERO_TOTAL_BYTES_DEPTH2 7618389
- NONZERO_TOTAL_BYTES_DU 1366765413
- ALL_PHASE_DU_TOTAL 1367088244
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7551410176

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-212 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (26; incl. `phase-muperfect` du 322831 below
depth2, and briefed present health197/release181/push257/stocksess37 zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage213` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status164/release181/hangsynth148/health197/assets205/stocksess37/push257 + own — release181/health197/assets205/stocksess37/push257 present, status164/hangsynth148 no dir at snapshot);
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

## Delta vs TMPIMAGE212

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE212:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE212 census scan: `phase-assets204`, `phase-hangsynth148`, `phase-health196`, `phase-push256`, `phase-release180`, `phase-status163`.
New at census snapshot scan: `phase-assets205`, `phase-health197`, `phase-push257`, `phase-release181`, `phase-stocksess37`.
Changed continuing: guard/ipa/muperfect delta 0.
Phase dirs excl. own 32 -> 31 (-1; +5 new (assets205, health197, push257, release181, stocksess37) -6 gone (assets204, hangsynth148, health196, push256, release180, status163) = -1; scan snapshot 31, endprobe 31).
Depth≤2 nonzero total 7682432 -> 7618389 (-64043; gone nonzero -67292 (assets204 3479, hangsynth148 59844, push256 3969),
new/changed nonzero +3249 (assets205 3249; gross new nonzero tokens 3479+59844+3969=67292),
gone zero -3 dirs (health196, release180, status163),
new zero +4 dirs (health197, push257, release181, stocksess37),
guard/ipa/muperfect delta 0,
net -64043).
Arithmetic: 7618389-7682432=-64043
Arithmetic: 1366765413-1366829456=-64043
Arithmetic: 1367088244-1367152287=-64043
Arithmetic: 31-32=-1
Arithmetic: 5-7=-2
Arithmetic: 26-25=1
Arithmetic: 7682432-3479-59844-3969+3249=7618389
DU nonzero total 1366829456 -> 1366765413 (-64043). All-phase du
total 1367152287 -> 1367088244 (-64043). Zero count 25 -> 26
(depth≤2; gone zero health196/release180/status163, gone nonzero assets204/hangsynth148/push256, new zero health197/push257/release181/stocksess37, new nonzero assets205).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS205 audit ABSENT at probe and at endprobe, scratch PRESENT at both census snapshots; snapshot values above govern. TMPIMAGE212 audit PRESENT at probe (20753 B, logs 6, scratch ABSENT). Release181 audit PRESENT 30166 at probe.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T08:42:46+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.444h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.513h) |
| tmp/phase-assets205 | 3249 | 3249 | 1 | 2026-12-12T08:41:55+02:00 | 2026-12-12T08:41:55+02:00 | ACTIVE briefed (<24h, 0.014h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.814h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.061h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.750h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.235h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 11.731h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.720h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.719h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.718h) |
| tmp/phase-health197 | 0 | 0 | 0 | 2026-12-12T08:42:06+02:00 | 2026-12-12T08:42:06+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.011h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.718h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 13.000h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.712h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.714h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.712h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 11.735h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.365h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.263h) |
| tmp/phase-push257 | 0 | 0 | 0 | 2026-12-12T08:41:50+02:00 | 2026-12-12T08:41:50+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.016h) |
| tmp/phase-release181 | 0 | 0 | 0 | 2026-12-12T08:42:04+02:00 | 2026-12-12T08:42:04+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.012h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.664h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.664h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.664h) |
| tmp/phase-stocksess37 | 0 | 0 | 0 | 2026-12-12T08:42:21+02:00 | 2026-12-12T08:42:21+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.007h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.663h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.876h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.263h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.364h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.673h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status164, tmp/phase-hangsynth148 no dir at snapshot scan.
Endprobe churn: +0 31 -> 31 excl. own (listdir only); sibling snapshots probe vs endprobe identical.
ASSETS205 sibling audit ABSENT at probe and at endprobe (logs 3, scratch PRESENT at both census snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 26 depth≤2; briefed-ACTIVE dirs present
 5 of 7 briefed slots excl. own at snapshot scan; endprobe 31 excl. own).
Nonzero depth≤2 total 7618389 B; nonzero `du -sb` total
1366765413 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367088244 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (13.622h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (13.000h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(10.765h old); touch newest 2026-12-11T19:50:13+02:00 (12.876h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:42:46+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE212/TMPIMAGE211/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:42:46+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE212 tokens
(untouched vs TMPIMAGE212); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 11.731 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.235 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 11.735 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:42:46+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 11.731h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.235h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 11.735h remaining). Live depth≤2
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
status164/release181/hangsynth148/health197/assets205/stocksess37/push257/tmpimage213 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE212 hours 11.764/13.268/11.768 at its probe, TMPIMAGE211 hours 11.793/13.297/11.797 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage213.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 26 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7618389,
NONZERO_TOTAL_BYTES_DU 1366765413, ALL_PHASE_DU_TOTAL 1367088244,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 11.731/13.235/11.735,
prior 11.764/13.268/11.768,
prior 11.793/13.297/11.797,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status164
tmp/phase-release181 tmp/phase-hangsynth148
tmp/phase-health197 tmp/phase-assets205
tmp/phase-stocksess37 tmp/phase-push257
tmp/phase-tmpimage213
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/phase-status163
tmp/stockxbl/xbl.elf,
delta arithmetic 7618389-7682432=-64043,
1366765413-1366829456=-64043, 1367088244-1367152287=-64043,
31-32=-1, 5-7=-2, 26-25=1,
7551410176, 7554625536,
-3215360, -64043, 13.622, 13.000, 12.876, 10.765,
30166, 20753, 67292, 3249,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage213-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage213/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage213-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage213-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage213-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage213-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage213.py`,
`logs/phase-tmpimage213-*.log`.
