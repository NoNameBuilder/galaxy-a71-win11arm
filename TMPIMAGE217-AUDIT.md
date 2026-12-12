# TMPIMAGE217 audit — `tmp/phase-*` census #217 (REPORT ONLY)
Lane TMPIMAGE217. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage217/` (census script, removed
at end, verified absent).
Logs: `logs/phase-tmpimage217-*.log`.
Harness: `scripts/test-tmpimage217.py`.
Sources read: `TMPIMAGE216-AUDIT.md` (31 dirs excl. own, 6 nonzero
 7623357 B depth≤2 / 1366770381 B du, 25 zero, stale 0,
 stockxbl keeper 4194304 B; HOLD trio fd10 11.631h /
 drivers2 13.135h / pack10 11.635h remaining then at
 2026-12-12T08:48:45+02:00 probe, crossings TODAY
 2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
 drivers2 / 2026-12-12T20:26:51+02:00 pack10,
 conditional 1366644356 B), `ASSETS208-AUDIT.md` sibling
 snapshot-or-absent (ABSENT at probe below, PRESENT 32050 at
 endprobe, logs 3, scratch PRESENT).
Primary evidence: `logs/phase-tmpimage217-census.log` (probe
 2026-12-12T08:50:10+02:00, cutoff 2026-12-11T08:50:10+02:00;
 end listdir re-check in same log 2026-12-12T08:50:11+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status167 audit ABSENT logs 1 scratch PRESENT;
release184 audit PRESENT 30738 logs 5 scratch ABSENT;
hangsynth151 audit ABSENT logs 1 scratch PRESENT;
health200 audit ABSENT logs 16 scratch PRESENT;
assets208 audit ABSENT logs 3 scratch PRESENT;
phoneready37 audit PRESENT 12446 logs 2 scratch ABSENT;
push259 audit PRESENT 4124 logs 6 scratch ABSENT;
tmpimage217 audit ABSENT logs 1 scratch PRESENT;
tmpimage216 audit PRESENT 21024 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status167 phase-release184 phase-hangsynth151 phase-health200 phase-assets208 phase-phoneready37 phase-push259 phase-tmpimage217.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 4 of 7 briefed slots excl. own (phase-assets208, phase-hangsynth151, phase-health200, phase-status167 present; phase-phoneready37, phase-push259, phase-release184 no dir at snapshot).
Own `phase-tmpimage217` excluded from counts.
Churn TMPIMAGE216 probe (2026-12-12T08:48:45+02:00) -> this probe scan (2026-12-12T08:50:10+02:00):
`phase-health199`, `phase-photorec35`, `phase-push259`, `phase-status166` dirs gone vs TMPIMAGE216 census;
`phase-assets208`, `phase-health200`, `phase-status167` dirs new at census snapshot vs TMPIMAGE216 census (next-generation lanes);
`phase-hangsynth151` continuing, size changed (below);
guard trio + ipa + muperfect unchanged;
ASSETS208 audit ABSENT at probe (logs 3, scratch PRESENT) and PRESENT 32050 at endprobe (logs 3, scratch PRESENT; snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T08:50:10+02:00 -> 2026-12-12T08:50:11+02:00: dir list 30 -> 30 excl. own (+0, listdir only, no sizes);
sibling snapshots probe vs endprobe differ only in assets208 (ABSENT -> PRESENT 32050).
Endprobe siblings: status167 audit ABSENT logs 1 scratch PRESENT; release184 audit PRESENT 30738 logs 5 scratch ABSENT; hangsynth151 audit ABSENT logs 1 scratch PRESENT; health200 audit ABSENT logs 16 scratch PRESENT; assets208 audit PRESENT 32050 logs 3 scratch PRESENT; phoneready37 audit PRESENT 12446 logs 2 scratch ABSENT; push259 audit PRESENT 4124 logs 6 scratch ABSENT; tmpimage217 audit ABSENT logs 1 scratch PRESENT; tmpimage216 audit PRESENT 21024 logs 6 scratch ABSENT.
Disk watch: census-live DF_FREE_LIVE 7529111552 at probe
(census log). TMPIMAGE216 probe token 7536984064.
Arithmetic: 7529111552-7536984064=-7872512
Arithmetic: 7671829-7623357=48472
Arithmetic: 1366818853-1366770381=48472
Arithmetic: 1367141684-1367093212=48472
Arithmetic: 30-31=-1
Arithmetic: 7-6=1
Arithmetic: 23-25=-2
Arithmetic: 7623357-6301-1916+3220+3822+49647=7671829
Arithmetic: -6301-1916+3220+3822+49647=48472
Arithmetic: 6301+1916=8217
Arithmetic: 3220+3822=7042
Arithmetic: 7042+49647=56689
Arithmetic: 56689-8217=48472
Arithmetic: 11997+3220+1668659+49647+117808+5816676+3822=7671829
Arithmetic: 430722241+3220+929689528+49647+117808+6232587+3822=1366818853
Arithmetic: 1366818853+322831=1367141684
Live free vs TMPIMAGE216 probe by -7872512 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7529111552 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7671829
- NONZERO_TOTAL_BYTES_DU 1366818853
- ALL_PHASE_DU_TOTAL 1367141684
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7529111552

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-216 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage217` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status167/release184/hangsynth151/health200/assets208/phoneready37/push259 + own — tmp/phase-status167 tmp/phase-release184 tmp/phase-hangsynth151 tmp/phase-health200 tmp/phase-assets208 tmp/phase-phoneready37 tmp/phase-push259 tmp/phase-tmpimage217 — 4 of 7 briefed present at snapshot scan: assets208, hangsynth151, health200, status167);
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

## Delta vs TMPIMAGE216

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE216:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE216 census scan: `phase-health199`, `phase-photorec35`, `phase-push259`, `phase-status166`.
New at census snapshot scan: `phase-assets208`, `phase-health200`, `phase-status167`.
Changed continuing: `phase-hangsynth151` 0 -> 49647 (+49647, zero->nonzero).
Phase dirs excl. own 31 -> 30 (-1; +3 new (assets208, health200, status167) -4 gone (health199, photorec35, push259, status166) = -1; scan snapshot 30, endprobe 30).
Depth≤2 nonzero total 7623357 -> 7671829 (+48472; gone nonzero -8217 (health199 6301, push259 1916),
new nonzero +7042 (assets208 3220, status167 3822),
changed continuing +49647 (hangsynth151),
gone zero -2 dirs (photorec35, status166),
new zero +1 dir (health200),
changed zero->nonzero -1 zero (hangsynth151),
guard/ipa/muperfect delta 0,
net +48472).
Arithmetic: 7671829-7623357=48472
Arithmetic: 1366818853-1366770381=48472
Arithmetic: 1367141684-1367093212=48472
Arithmetic: 30-31=-1
Arithmetic: 7-6=1
Arithmetic: 23-25=-2
Arithmetic: 7623357-6301-1916+3220+3822+49647=7671829
DU nonzero total 1366770381 -> 1366818853 (+48472). All-phase du
total 1367093212 -> 1367141684 (+48472). Zero count 25 -> 23
(depth≤2; gone zero photorec35/status166, gone nonzero health199/push259, new zero health200, new nonzero assets208/status167, changed hangsynth151 zero->nonzero).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS208 audit ABSENT at probe and PRESENT 32050 at endprobe, scratch PRESENT at both census snapshots; snapshot values above govern. TMPIMAGE216 audit PRESENT at probe (21024 B, logs 6, scratch ABSENT). Status167 audit ABSENT, release184 PRESENT 30738, hangsynth151 ABSENT, health200 ABSENT, phoneready37 PRESENT 12446, push259 PRESENT 4124 at probe.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T08:50:10+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.568h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.636h) |
| tmp/phase-assets208 | 3220 | 3220 | 1 | 2026-12-12T08:49:11+02:00 | 2026-12-12T08:49:11+02:00 | ACTIVE briefed (<24h, 0.016h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.937h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.185h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.873h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.112h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 11.607h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.843h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.842h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.842h) |
| tmp/phase-hangsynth151 | 49647 | 49647 | 1 | 2026-12-12T08:49:51+02:00 | 2026-12-12T08:50:03+02:00 | ACTIVE briefed (<24h, 0.002h) |
| tmp/phase-health200 | 0 | 0 | 0 | 2026-12-12T08:49:46+02:00 | 2026-12-12T08:49:46+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.007h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.842h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 13.123h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.836h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.837h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.835h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 11.611h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.489h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.387h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.787h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.787h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.787h) |
| tmp/phase-status167 | 3822 | 3822 | 1 | 2026-12-12T08:50:07+02:00 | 2026-12-12T08:50:07+02:00 | ACTIVE briefed (<24h, 0.001h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.786h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.999h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.387h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.487h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.797h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-phoneready37, tmp/phase-push259, tmp/phase-release184 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets208, tmp/phase-hangsynth151, tmp/phase-health200, tmp/phase-status167.
Endprobe churn: +0 30 -> 30 excl. own (listdir only); sibling snapshots probe vs endprobe differ only assets208.
ASSETS208 sibling audit ABSENT at probe, PRESENT 32050 at endprobe (logs 3, scratch PRESENT at both census snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
 4 of 7 briefed slots excl. own at snapshot scan; endprobe 30 excl. own).
Nonzero depth≤2 total 7671829 B; nonzero `du -sb` total
1366818853 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367141684 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (13.746h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (13.123h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(10.888h old); touch newest 2026-12-11T19:50:13+02:00 (12.999h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:50:10+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE216/TMPIMAGE215/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:50:10+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE216 tokens
(untouched vs TMPIMAGE216); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 11.607 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.112 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 11.611 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:50:10+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 11.607h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.112h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 11.611h remaining). Live depth≤2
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
status167/release184/hangsynth151/health200/assets208/phoneready37/push259/tmpimage217 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE216 hours 11.631/13.135/11.635 at its probe, TMPIMAGE215 hours 11.661/13.165/11.665 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage217.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7671829,
NONZERO_TOTAL_BYTES_DU 1366818853, ALL_PHASE_DU_TOTAL 1367141684,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 11.607/13.112/11.611,
prior 11.631/13.135/11.635,
prior2 11.661/13.165/11.665,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status167
tmp/phase-release184 tmp/phase-hangsynth151
tmp/phase-health200 tmp/phase-assets208
tmp/phase-phoneready37 tmp/phase-push259
tmp/phase-tmpimage217
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/phase-health199 tmp/phase-photorec35
tmp/phase-push259 tmp/phase-status166
tmp/stockxbl/xbl.elf,
delta arithmetic 7671829-7623357=48472,
1366818853-1366770381=48472, 1367141684-1367093212=48472,
30-31=-1, 7-6=1, 23-25=-2,
7529111552, 7536984064,
-7872512, 48472, 13.746, 13.123, 12.999, 10.888,
30738, 12446, 32050, 21024, 4124, 3220, 3822, 49647, 6301, 1916,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage217-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage217/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage217-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage217-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage217-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage217-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage217.py`,
`logs/phase-tmpimage217-*.log`.
