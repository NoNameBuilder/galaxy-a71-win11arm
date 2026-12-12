# TMPIMAGE291 audit — `tmp/phase-*` census #291 (REPORT ONLY)
Lane TMPIMAGE291. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage291/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage291-*.log`.
Harness: `scripts/test-tmpimage291.py`.
Sources read: `TMPIMAGE290-AUDIT.md` (30 dirs excl. own scan, 4 nonzero
7615140 B depth≤2 / 1366762164 B du, 26 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.790h /
drivers2 9.294h / pack10 7.794h remaining then at
2026-12-12T12:39:12+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6423859200 at TMPIMAGE290),
`ASSETS276-AUDIT.md` sibling snapshot PRESENT at probe below (26050 B, logs 10, scratch False; dir gone at census scan).
Primary evidence: `logs/phase-tmpimage291-census.log` (probe
2026-12-12T12:41:07+02:00, cutoff 2026-12-11T12:41:07+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status209 audit PRESENT 64454 logs 3 scratch True;
release252 audit PRESENT 29901 logs 6 scratch False;
hangsynth196 audit ABSENT logs 5 scratch False;
health267 audit ABSENT logs 0 scratch False;
assets276 audit PRESENT 26050 logs 10 scratch False;
stocksess54 audit PRESENT 17766 logs 0 scratch False;
push308 audit ABSENT logs 0 scratch True;
tmpimage291 audit ABSENT logs 1 scratch True (own census log at probe);
tmpimage290 audit PRESENT 20885 logs 6 scratch False.
ACTIVE_NAMES phase-assets276 phase-hangsynth196 phase-health267 phase-push308 phase-release252 phase-status209 phase-stocksess54 phase-tmpimage291.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
2 of 7 briefed slots excl. own (phase-status209, phase-push308 present; phase-assets276, phase-hangsynth196, phase-health267, phase-release252, phase-stocksess54 no dir at snapshot).
Own `phase-tmpimage291` excluded from counts.
Churn TMPIMAGE290 probe (2026-12-12T12:39:12+02:00) -> this probe scan (2026-12-12T12:41:07+02:00):
`phase-assets276`, `phase-shafix100`, `phase-stockready55` dirs gone vs TMPIMAGE290 census scan;
`phase-push308` dir new at census snapshot scan vs TMPIMAGE290 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS276 audit PRESENT at probe (26050 B, logs 10, scratch False); sibling snapshot recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 28 -> 28 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6397624320 at probe
(census log). TMPIMAGE290 probe token 6423859200.
DF_FREE_END 6374322176 at census end (churn during census).
Arithmetic: 7620749-7615140=5609
Arithmetic: 1366767773-1366762164=5609
Arithmetic: 1367090604-1367084995=5609
Arithmetic: 28-30=-2
Arithmetic: 5-4=1
Arithmetic: 23-26=-3
Arithmetic: 1668659+11997+5816676+117808+5609=7620749
Arithmetic: 929689528+430722241+6232587+117808+5609=1366767773
Arithmetic: 1366767773+322831=1367090604
Arithmetic: 1366644356+117808+5609=1366767773
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6397624320-6423859200=-26234880
Arithmetic: 6374322176-6397624320=-23302144
Arithmetic: 6374322176-6423580672=-49258496
Arithmetic: 7.790-7.758=0.032
Arithmetic: 9.294-9.262=0.032
Arithmetic: 7.794-7.762=0.032
Live free vs TMPIMAGE290 probe by -26234880 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6397624320 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7620749
- NONZERO_TOTAL_BYTES_DU 1366767773
- ALL_PHASE_DU_TOTAL 1367090604
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6397624320
- DF_FREE_END 6374322176

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-290 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage291` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status209/release252/hangsynth196/health267/assets276/stocksess54/push308 + own — tmp/phase-status209 tmp/phase-release252 tmp/phase-hangsynth196 tmp/phase-health267 tmp/phase-assets276 tmp/phase-stocksess54 tmp/phase-push308 tmp/phase-tmpimage291 — 2 of 7 briefed present at snapshot scan: status209, push308);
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

Derived ACTIVE live at probe: status209 scratch True + audit PRESENT 64454 logs 3 (dir present scan); release252 audit PRESENT 29901 logs 6 scratch False (no dir at scan); hangsynth196 audit ABSENT logs 5 scratch False (no dir at scan); health267 audit ABSENT logs 0 scratch False (no dir at scan); assets276 audit PRESENT 26050 logs 10 scratch False (no dir at scan, gone vs TMPIMAGE290 scan); stocksess54 audit PRESENT 17766 logs 0 scratch False (no dir at scan); push308 audit ABSENT logs 0 scratch True (dir present scan, 5609 B).

## Delta vs TMPIMAGE290

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE290:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-push308` (5609 nonzero). Gone vs TMPIMAGE290 census scan: `phase-assets276` (0 zero), `phase-shafix100` (0 zero), `phase-stockready55` (0 zero). Changed among survivors: push308 is new nonzero; other survivors unchanged (guard trio/ipa/muperfect exact; other survivors zero unchanged).
Phase dirs excl. own 30 -> 28 (-2; +1 new -3 gone (assets276/shafix100/stockready55) = -2; scan snapshot 28, census end 28).
Depth≤2 nonzero total 7615140 -> 7620749 (+5609; new push308 5609, gone dirs all zero, net nonzero +1 (4 -> 5), net zero -3 (26 -> 23), guard/ipa/muperfect delta 0).
DU nonzero total 1366762164 -> 1366767773 (+5609). All-phase du
total 1367084995 -> 1367090604 (+5609). Zero count 26 -> 23
(depth≤2; gone zero assets276/shafix100/stockready55 -3 zero, new nonzero push308 +0 zero, net -3; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS276 audit PRESENT at probe (26050 B, logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE290 audit PRESENT (see prior census). Status209 PRESENT at probe (64454, logs 3, scratch True); release252 PRESENT at probe (29901, logs 6, scratch False); hangsynth196 ABSENT at probe (logs 5, scratch False); health267 ABSENT at probe (logs 0, scratch False); assets276 PRESENT at probe (26050, logs 10, scratch False); stocksess54 PRESENT at probe (17766, logs 0, scratch False); push308 ABSENT at probe (logs 0, scratch True). Endprobe churn +0 (28 -> 28).
Briefed-ACTIVE absent dirs at scan: tmp/phase-assets276, tmp/phase-hangsynth196, tmp/phase-health267, tmp/phase-release252, tmp/phase-stocksess54 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status209, tmp/phase-push308.
Briefed set change vs TMPIMAGE290: release252 replaces release251, health267 added, assets276 replaces assets275, stocksess54 replaces stockready55, push308 replaces push307, shafix100 dropped (superseded briefed set this lane).
Guard trio fd10/drivers2/pack10 remaining then 7.790/9.294/7.794 at TMPIMAGE290 probe -> now 7.758/9.262/7.762 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:41:07+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.417h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.485h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.786h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.034h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.722h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.262h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.758h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.692h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.692h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.691h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.691h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 16.972h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.685h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.686h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.684h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.762h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.338h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.236h) |
| tmp/phase-push308 | 5609 | 5609 | 1 | 2026-12-12T12:39:52+02:00 | 2026-12-12T12:40:52+02:00 | ACTIVE briefed nonzero (<24h, 0.004h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.637h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.636h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.636h) |
| tmp/phase-status209 | 0 | 0 | 0 | 2026-12-12T12:38:57+02:00 | 2026-12-12T12:38:57+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.036h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.636h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.848h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.236h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.336h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.646h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-assets276, tmp/phase-hangsynth196, tmp/phase-health267, tmp/phase-release252, tmp/phase-stocksess54 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status209, tmp/phase-push308.
Endprobe churn: scan 28 -> census end 28 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS276 sibling audit PRESENT at probe (26050 B, logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
2 of 7 briefed slots excl. own at snapshot scan; census end 28 excl. own).
Nonzero depth≤2 total 7620749 B; nonzero `du -sb` total
1366767773 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367090604 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.595h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (16.972h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.738h old); touch newest 2026-12-11T19:50:13+02:00 (16.848h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:41:07+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE290/TMPIMAGE289/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:41:07+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE290 tokens
(untouched vs TMPIMAGE290); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.758 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.262 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.762 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:41:07+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.758h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 9.262h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 7.762h remaining). Live depth≤2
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
status209/release252/hangsynth196/health267/assets276/stocksess54/push308/tmpimage291 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE290 hours 7.790/9.294/7.794 at its probe, TMPIMAGE289 hours 7.814/9.318/7.818 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage291.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7620749,
NONZERO_TOTAL_BYTES_DU 1366767773, ALL_PHASE_DU_TOTAL 1367090604,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.758/9.262/7.762,
prior 7.790/9.294/7.794,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status209
tmp/phase-release252 tmp/phase-hangsynth196
tmp/phase-health267 tmp/phase-assets276
tmp/phase-stocksess54 tmp/phase-push308
tmp/phase-tmpimage291
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-push308
tmp/phase-assets276 tmp/phase-shafix100 tmp/phase-stockready55
tmp/stockxbl/xbl.elf,
delta arithmetic 7620749-7615140=5609,
1366767773-1366762164=5609, 1367090604-1367084995=5609,
28-30=-2, 5-4=1, 23-26=-3,
6397624320, 6423859200,
-26234880, -49258496, -23302144, 5609,
64454, 29901, 26050, 17766, 20885, 17.595, 16.972, 16.848, 14.738,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage291-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage291/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage291-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage291-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage291-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage291-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage291.py`,
`logs/phase-tmpimage291-*.log`.
