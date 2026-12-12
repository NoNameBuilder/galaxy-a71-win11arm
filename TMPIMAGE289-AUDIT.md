# TMPIMAGE289 audit — `tmp/phase-*` census #289 (REPORT ONLY)
Lane TMPIMAGE289. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage289/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage289-*.log`.
Harness: `scripts/test-tmpimage289.py`.
Sources read: `TMPIMAGE288-AUDIT.md` (30 dirs excl. own scan, 6 nonzero
7669879 B depth≤2 / 1366816903 B du, 24 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.836h /
drivers2 9.340h / pack10 7.840h remaining then at
2026-12-12T12:36:27+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6454214656 at TMPIMAGE288),
`ASSETS275-AUDIT.md` sibling snapshot-or-absent PRESENT at probe below (25379 B, logs 0, scratch False; was ABSENT at TMPIMAGE288 probe).
Primary evidence: `logs/phase-tmpimage289-census.log` (probe
2026-12-12T12:37:46+02:00, cutoff 2026-12-11T12:37:46+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status208 audit PRESENT 59010 logs 4 scratch False;
release250 audit PRESENT 30163 logs 5 scratch False;
hangsynth196 audit ABSENT logs 0 scratch False;
health266 audit PRESENT 21117 logs 20 scratch False;
assets275 audit PRESENT 25379 logs 0 scratch False;
phoneready52 audit PRESENT 11837 logs 4 scratch False;
push307 audit ABSENT logs 1 scratch True;
tmpimage289 audit ABSENT logs 1 scratch True (own census log at probe).
ACTIVE_NAMES phase-status208 phase-release250 phase-hangsynth196 phase-health266 phase-assets275 phase-phoneready52 phase-push307 phase-tmpimage289.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
1 of 7 briefed slots excl. own (phase-push307 present; phase-status208, phase-release250, phase-hangsynth196, phase-health266, phase-assets275, phase-phoneready52 no dir at snapshot).
Own `phase-tmpimage289` excluded from counts.
Churn TMPIMAGE288 probe (2026-12-12T12:36:27+02:00) -> this probe scan (2026-12-12T12:37:46+02:00):
`phase-hangsynth195`, `phase-health266`, `phase-status208` dirs gone vs TMPIMAGE288 census scan;
no dir new at census snapshot scan vs TMPIMAGE288 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS275 audit PRESENT at probe (25379 B, logs 0, scratch False); sibling snapshot recorded.
Churn volatile during census minutes — snapshot only.
Pre-scan transient note: initial listdir seconds before census saw `phase-phoneready52` and `phase-status208` dirs; both absent at census scan (counted absent; status208 also gone vs TMPIMAGE288).
Endprobe churn: dir list 27 -> 27 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6435442688 at probe
(census log). TMPIMAGE288 probe token 6454214656.
DF_FREE_END 6435434496 at census end (churn during census).
Arithmetic: 7615140-7669879=-54739
Arithmetic: 1366762164-1366816903=-54739
Arithmetic: 1367084995-1367139734=-54739
Arithmetic: 27-30=-3
Arithmetic: 4-6=-2
Arithmetic: 23-24=-1
Arithmetic: 51469+3270=54739
Arithmetic: 1668659+11997+5816676+117808=7615140
Arithmetic: 929689528+430722241+6232587+117808=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6435442688-6454214656=-18771968
Arithmetic: 6435434496-6435442688=-8192
Arithmetic: 6435434496-6454214656=-18780160
Arithmetic: 7.836-7.814=0.022
Arithmetic: 9.340-9.318=0.022
Arithmetic: 7.840-7.818=0.022
Live free vs TMPIMAGE288 probe by -18771968 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6435442688 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 27
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7615140
- NONZERO_TOTAL_BYTES_DU 1366762164
- ALL_PHASE_DU_TOTAL 1367084995
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6435442688
- DF_FREE_END 6435434496

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-288 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage289` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status208/release250/hangsynth196/health266/assets275/phoneready52/push307 + own — tmp/phase-status208 tmp/phase-release250 tmp/phase-hangsynth196 tmp/phase-health266 tmp/phase-assets275 tmp/phase-phoneready52 tmp/phase-push307 tmp/phase-tmpimage289 — 1 of 7 briefed present at snapshot scan: push307);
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

## Delta vs TMPIMAGE288

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE288:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: none vs TMPIMAGE288 census scan. Gone vs TMPIMAGE288 census scan: `phase-hangsynth195` (51469 nonzero), `phase-health266` (3270 nonzero), `phase-status208` (0 zero). Changed among survivors: none noted (guard trio/ipa/muperfect exact; other survivors zero unchanged).
Phase dirs excl. own 30 -> 27 (-3; +0 new -3 gone (hangsynth195, health266, status208) = -3; scan snapshot 27, census end 27).
Depth≤2 nonzero total 7669879 -> 7615140 (-54739; hangsynth195 51469 -> gone, health266 3270 -> gone, status208 0 -> gone, gone nonzero -2 dir, gone zero -1 dir, net nonzero -2 (6 -> 4), net zero -1 (24 -> 23), guard/ipa/muperfect delta 0, net -54739).
DU nonzero total 1366816903 -> 1366762164 (-54739). All-phase du
total 1367139734 -> 1367084995 (-54739). Zero count 24 -> 23
(depth≤2; gone zero status208 -1 zero, gone nonzero hangsynth195/health266 no zero effect, net -1; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS275 audit PRESENT at probe (25379 B, logs 0, scratch False at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE288 audit PRESENT (see prior census). Status208 PRESENT at probe (59010, logs 4, scratch False); release250 PRESENT at probe (30163, logs 5, scratch False); hangsynth196 ABSENT at probe (logs 0, scratch False); health266 PRESENT at probe (21117, logs 20, scratch False); assets275 PRESENT at probe (25379, logs 0, scratch False); phoneready52 PRESENT at probe (11837, logs 4, scratch False); push307 ABSENT at probe (logs 1, scratch True). Endprobe churn +0 (27 -> 27).
Briefed-ACTIVE absent dirs at scan: tmp/phase-status208, tmp/phase-release250, tmp/phase-hangsynth196, tmp/phase-health266, tmp/phase-assets275, tmp/phase-phoneready52 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-push307.
Briefed set change vs TMPIMAGE288: hangsynth196 replaces hangsynth195, phoneready52 added, photorec50 dropped (superseded briefed set this lane).
Guard trio fd10/drivers2/pack10 remaining then 7.836/9.340/7.840 at TMPIMAGE288 probe -> now 7.814/9.318/7.818 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:37:46+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.361h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.429h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.730h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.978h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.666h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.318h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.814h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.636h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.636h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.635h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.635h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 16.916h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.629h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.630h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.628h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.818h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.282h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.180h) |
| tmp/phase-push307 | 0 | 0 | 0 | 2026-12-12T12:36:03+02:00 | 2026-12-12T12:36:03+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.028h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.581h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.580h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.580h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.580h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.792h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.180h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.280h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.590h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status208, tmp/phase-release250, tmp/phase-hangsynth196, tmp/phase-health266, tmp/phase-assets275, tmp/phase-phoneready52 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-push307.
Endprobe churn: scan 27 -> census end 27 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS275 sibling audit PRESENT at probe (25379 B, logs 0, scratch False at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 27 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
1 of 7 briefed slots excl. own at snapshot scan; census end 27 excl. own).
Nonzero depth≤2 total 7615140 B; nonzero `du -sb` total
1366762164 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367084995 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.539h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (16.916h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.682h old); touch newest 2026-12-11T19:50:13+02:00 (16.792h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:37:46+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE288/TMPIMAGE287/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:37:46+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE288 tokens
(untouched vs TMPIMAGE288); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.814 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.318 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.818 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:37:46+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.814h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 9.318h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 7.818h remaining). Live depth≤2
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
status208/release250/hangsynth196/health266/assets275/phoneready52/push307/tmpimage289 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE288 hours 7.836/9.340/7.840 at its probe, TMPIMAGE287 hours 7.876/9.381/7.880 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage289.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 27, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7615140,
NONZERO_TOTAL_BYTES_DU 1366762164, ALL_PHASE_DU_TOTAL 1367084995,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.814/9.318/7.818,
prior 7.836/9.340/7.840,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status208
tmp/phase-release250 tmp/phase-hangsynth196
tmp/phase-health266 tmp/phase-assets275
tmp/phase-phoneready52 tmp/phase-push307
tmp/phase-tmpimage289
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/phase-push307
tmp/phase-hangsynth195 tmp/phase-health266 tmp/phase-status208
tmp/stockxbl/xbl.elf,
delta arithmetic 7615140-7669879=-54739,
1366762164-1366816903=-54739, 1367084995-1367139734=-54739,
27-30=-3, 4-6=-2, 23-24=-1,
6435442688, 6454214656,
-18771968, -18780160, -8192, -54739, 0,
51469, 3270, 59010, 30163, 21117, 25379, 11837, 17.539, 16.916, 16.792, 14.682,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage289-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage289/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage289-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage289-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage289-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage289-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage289.py`,
`logs/phase-tmpimage289-*.log`.
