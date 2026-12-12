# TMPIMAGE290 audit — `tmp/phase-*` census #290 (REPORT ONLY)
Lane TMPIMAGE290. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage290/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage290-*.log`.
Harness: `scripts/test-tmpimage290.py`.
Sources read: `TMPIMAGE289-AUDIT.md` (27 dirs excl. own scan, 4 nonzero
7615140 B depth≤2 / 1366762164 B du, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.814h /
drivers2 9.318h / pack10 7.818h remaining then at
2026-12-12T12:37:46+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6435442688 at TMPIMAGE289),
`ASSETS275-AUDIT.md` sibling snapshot-or-absent PRESENT at probe below (25379 B, logs 10, scratch False; was PRESENT logs 0 at TMPIMAGE289 probe).
Primary evidence: `logs/phase-tmpimage290-census.log` (probe
2026-12-12T12:39:12+02:00, cutoff 2026-12-11T12:39:12+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status209 audit ABSENT logs 1 scratch True;
release251 audit PRESENT 29863 logs 6 scratch False;
hangsynth196 audit ABSENT logs 0 scratch False;
shafix100 audit PRESENT 3778 logs 2 scratch True;
assets275 audit PRESENT 25379 logs 10 scratch False;
stockready55 audit PRESENT 7834 logs 3 scratch True;
push307 audit PRESENT 4614 logs 8 scratch False;
tmpimage290 audit ABSENT logs 1 scratch True (own census log at probe);
tmpimage289 audit PRESENT 20697 logs 6 scratch False.
ACTIVE_NAMES phase-status209 phase-release251 phase-hangsynth196 phase-shafix100 phase-assets275 phase-stockready55 phase-push307 phase-tmpimage290.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-status209, phase-shafix100, phase-stockready55 present; phase-release251, phase-hangsynth196, phase-assets275, phase-push307 no dir at snapshot).
Own `phase-tmpimage290` excluded from counts.
Churn TMPIMAGE289 probe (2026-12-12T12:37:46+02:00) -> this probe scan (2026-12-12T12:39:12+02:00):
`phase-push307` dir gone vs TMPIMAGE289 census scan;
`phase-assets276`, `phase-shafix100`, `phase-status209`, `phase-stockready55` dirs new at census snapshot scan vs TMPIMAGE289 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS275 audit PRESENT at probe (25379 B, logs 10, scratch False); sibling snapshot recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 30 -> 30 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6423859200 at probe
(census log). TMPIMAGE289 probe token 6435442688.
DF_FREE_END 6423580672 at census end (churn during census).
Arithmetic: 7615140-7615140=0
Arithmetic: 1366762164-1366762164=0
Arithmetic: 1367084995-1367084995=0
Arithmetic: 30-27=3
Arithmetic: 4-4=0
Arithmetic: 26-23=3
Arithmetic: 1668659+11997+5816676+117808=7615140
Arithmetic: 929689528+430722241+6232587+117808=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6423859200-6435442688=-11583488
Arithmetic: 6423580672-6423859200=-278528
Arithmetic: 6423580672-6435434496=-11853824
Arithmetic: 7.814-7.790=0.024
Arithmetic: 9.318-9.294=0.024
Arithmetic: 7.818-7.794=0.024
Live free vs TMPIMAGE289 probe by -11583488 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6423859200 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 26
- NONZERO_TOTAL_BYTES_DEPTH2 7615140
- NONZERO_TOTAL_BYTES_DU 1366762164
- ALL_PHASE_DU_TOTAL 1367084995
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6423859200
- DF_FREE_END 6423580672

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-289 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (26; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage290` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status209/release251/hangsynth196/shafix100/assets275/stockready55/push307 + own — tmp/phase-status209 tmp/phase-release251 tmp/phase-hangsynth196 tmp/phase-shafix100 tmp/phase-assets275 tmp/phase-stockready55 tmp/phase-push307 tmp/phase-tmpimage290 — 3 of 7 briefed present at snapshot scan: status209, shafix100, stockready55);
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

## Delta vs TMPIMAGE289

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE289:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets276` (0 zero), `phase-shafix100` (0 zero), `phase-status209` (0 zero), `phase-stockready55` (0 zero) vs TMPIMAGE289 census scan. Gone vs TMPIMAGE289 census scan: `phase-push307` (0 zero). Changed among survivors: none noted (guard trio/ipa/muperfect exact; other survivors zero unchanged).
Phase dirs excl. own 27 -> 30 (+3; +4 new -1 gone (push307) = +3; scan snapshot 30, census end 30).
Depth≤2 nonzero total 7615140 -> 7615140 (0; new dirs all zero, gone push307 0 zero, net nonzero 0 (4 -> 4), net zero +3 (23 -> 26), guard/ipa/muperfect delta 0).
DU nonzero total 1366762164 -> 1366762164 (0). All-phase du
total 1367084995 -> 1367084995 (0). Zero count 23 -> 26
(depth≤2; new zero assets276/shafix100/status209/stockready55 +4 zero, gone zero push307 -1 zero, net +3; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS275 audit PRESENT at probe (25379 B, logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE289 audit PRESENT (see prior census). Status209 ABSENT at probe (logs 1, scratch True); release251 PRESENT at probe (29863, logs 6, scratch False); hangsynth196 ABSENT at probe (logs 0, scratch False); shafix100 PRESENT at probe (3778, logs 2, scratch True); assets275 PRESENT at probe (25379, logs 10, scratch False); stockready55 PRESENT at probe (7834, logs 3, scratch True); push307 PRESENT at probe (4614, logs 8, scratch False). Endprobe churn +0 (30 -> 30).
Briefed-ACTIVE absent dirs at scan: tmp/phase-release251, tmp/phase-hangsynth196, tmp/phase-assets275, tmp/phase-push307 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status209, tmp/phase-shafix100, tmp/phase-stockready55.
Briefed set change vs TMPIMAGE289: status209 replaces status208, release251 replaces release250, shafix100 added, stockready55 added, health266 dropped, phoneready52 dropped (superseded briefed set this lane).
Guard trio fd10/drivers2/pack10 remaining then 7.814/9.318/7.818 at TMPIMAGE289 probe -> now 7.790/9.294/7.794 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:39:12+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.385h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.453h) |
| tmp/phase-assets276 | 0 | 0 | 0 | 2026-12-12T12:39:08+02:00 | 2026-12-12T12:39:08+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.001h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.754h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.002h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.690h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.294h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.790h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.660h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.660h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.659h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.659h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 16.940h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.653h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.654h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.652h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.794h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.306h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.204h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.605h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.604h) |
| tmp/phase-shafix100 | 0 | 0 | 0 | 2026-12-12T12:39:03+02:00 | 2026-12-12T12:39:03+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.002h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.604h) |
| tmp/phase-status209 | 0 | 0 | 0 | 2026-12-12T12:38:57+02:00 | 2026-12-12T12:38:57+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.004h) |
| tmp/phase-stockready55 | 0 | 0 | 0 | 2026-12-12T12:39:02+02:00 | 2026-12-12T12:39:02+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.003h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.604h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.816h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.204h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.304h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.614h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release251, tmp/phase-hangsynth196, tmp/phase-assets275, tmp/phase-push307 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status209, tmp/phase-shafix100, tmp/phase-stockready55.
Endprobe churn: scan 30 -> census end 30 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS275 sibling audit PRESENT at probe (25379 B, logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 26 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 30 excl. own).
Nonzero depth≤2 total 7615140 B; nonzero `du -sb` total
1366762164 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367084995 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.563h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (16.940h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.706h old); touch newest 2026-12-11T19:50:13+02:00 (16.816h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:39:12+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE289/TMPIMAGE288/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:39:12+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE289 tokens
(untouched vs TMPIMAGE289); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.790 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.294 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.794 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:39:12+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.790h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 9.294h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 7.794h remaining). Live depth≤2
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
status209/release251/hangsynth196/shafix100/assets275/stockready55/push307/tmpimage290 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE289 hours 7.814/9.318/7.818 at its probe, TMPIMAGE288 hours 7.836/9.340/7.840 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage290.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 26 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7615140,
NONZERO_TOTAL_BYTES_DU 1366762164, ALL_PHASE_DU_TOTAL 1367084995,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.790/9.294/7.794,
prior 7.814/9.318/7.818,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status209
tmp/phase-release251 tmp/phase-hangsynth196
tmp/phase-shafix100 tmp/phase-assets275
tmp/phase-stockready55 tmp/phase-push307
tmp/phase-tmpimage290
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/phase-assets276
tmp/phase-push307
tmp/stockxbl/xbl.elf,
delta arithmetic 7615140-7615140=0,
1366762164-1366762164=0, 1367084995-1367084995=0,
30-27=3, 4-4=0, 26-23=3,
6423859200, 6435442688,
-11583488, -11853824, -278528, 0,
29863, 3778, 25379, 7834, 4614, 20697, 17.563, 16.940, 16.816, 14.706,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage290-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage290/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage290-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage290-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage290-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage290-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage290.py`,
`logs/phase-tmpimage290-*.log`.
