# TMPIMAGE227 audit — `tmp/phase-*` census #227 (REPORT ONLY)
Lane TMPIMAGE227. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage227/` (census script, removed
at end, verified absent).
Logs: `logs/phase-tmpimage227-*.log`.
Harness: `scripts/test-tmpimage227.py`.
Sources read: `TMPIMAGE226-AUDIT.md` (31 dirs excl. own scan, 7 nonzero
  7627834 B depth≤2 / 1366774858 B du, 24 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 11.261h /
  drivers2 12.765h / pack10 11.265h remaining then at
  2026-12-12T09:10:58+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS216-AUDIT.md` sibling
  snapshot-or-absent (ABSENT at probe below, logs 0, scratch ABSENT).
Primary evidence: `logs/phase-tmpimage227-census.log` (probe
 2026-12-12T09:13:51+02:00, cutoff 2026-12-11T09:13:51+02:00;
 end listdir re-check in same log 2026-12-12T09:13:52+02:00,
 names/mtimes only, no sizes; second endprobe
 `logs/phase-tmpimage227-endprobe.log` 2026-12-12T09:14:06+02:00).
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status173 audit ABSENT logs 1 scratch PRESENT;
release194 audit PRESENT 30265 logs 3 scratch ABSENT;
hangsynth157 audit ABSENT logs 1 scratch PRESENT;
health208 audit PRESENT 21447 logs 19 scratch ABSENT;
assets216 audit ABSENT logs 0 scratch ABSENT;
photorec37 audit PRESENT 13012 logs 6 scratch ABSENT;
push267 audit ABSENT logs 2 scratch PRESENT;
tmpimage227 audit ABSENT logs 1 scratch PRESENT;
tmpimage226 audit PRESENT 21161 logs 7 scratch ABSENT.
ACTIVE_NAMES phase-status173 phase-release194 phase-hangsynth157 phase-health208 phase-assets216 phase-photorec37 phase-push267 phase-tmpimage227.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 3 of 7 briefed slots excl. own (phase-status173, phase-hangsynth157, phase-push267 present; phase-release194, phase-health208, phase-assets216, phase-photorec37 no dir at snapshot).
Own `phase-tmpimage227` excluded from counts.
Churn TMPIMAGE226 probe (2026-12-12T09:10:58+02:00) -> this probe scan (2026-12-12T09:13:51+02:00):
`phase-devsess39`, `phase-health208`, `phase-push266`, `phase-release193` dirs gone vs TMPIMAGE226 census;
`phase-hangsynth157`, `phase-push267` dirs new at census snapshot scan vs TMPIMAGE226 census (next-generation/concurrent lanes);
guard trio + ipa + muperfect unchanged;
ASSETS216 audit ABSENT at probe (logs 0, scratch ABSENT); snapshot-or-absent, may churn after probe — snapshot only.
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T09:13:51+02:00 -> 2026-12-12T09:13:52+02:00: dir list 29 -> 29 excl. own (0, listdir only, no sizes; none added/removed);
second endprobe 2026-12-12T09:14:06+02:00 shows 29 excl. own (identical list; release194 logs 5, push267 logs 4 then) — volatile churn after probe, snapshot above governs.
Endprobe siblings at census endprobe: dir list identical 29; sibling audits status173 ABSENT, release194 30265, hangsynth157 ABSENT, health208 21447, assets216 ABSENT, photorec37 13012, push267 ABSENT, tmpimage226 21161 on recheck.
Disk watch: census-live DF_FREE_LIVE 7453732864 at probe
(census log). TMPIMAGE226 probe token 7480999936.
Arithmetic: 7453732864-7480999936=-27267072
Arithmetic: 7457427456-7453732864=3694592
Arithmetic: 7670034-7627834=42200
Arithmetic: 1366817058-1366774858=42200
Arithmetic: 1367139889-1367097689=42200
Arithmetic: 29-31=-2
Arithmetic: 6-7=-1
Arithmetic: 23-24=-1
Arithmetic: 48213-6013=42200
Arithmetic: 6013-57862=-51849
Arithmetic: 7627834-6013+48213=7670034
Arithmetic: 11997+1668659+117808+48213+5816676+6681=7670034
Arithmetic: 430722241+929689528+117808+48213+6232587+6681=1366817058
Arithmetic: 1366817058+322831=1367139889
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE226 probe by -27267072 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7453732864 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7670034
- NONZERO_TOTAL_BYTES_DU 1366817058
- ALL_PHASE_DU_TOTAL 1367139889
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7453732864
- DF_FREE_END 7457427456

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-226 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2, `phase-push267` briefed zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage227` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status173/release194/hangsynth157/health208/assets216/photorec37/push267 + own — tmp/phase-status173 tmp/phase-release194 tmp/phase-hangsynth157 tmp/phase-health208 tmp/phase-assets216 tmp/phase-photorec37 tmp/phase-push267 tmp/phase-tmpimage227 — 3 of 7 briefed present at snapshot scan: status173, hangsynth157, push267);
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

## Delta vs TMPIMAGE226

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE226:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE226 census scan: `phase-devsess39`, `phase-health208`, `phase-push266`, `phase-release193`.
New at census snapshot scan: `phase-hangsynth157`, `phase-push267`.
Phase dirs excl. own 31 -> 29 (-2; +2 new (hangsynth157, push267) -4 gone (devsess39, health208, push266, release193) = -2; scan snapshot 29, endprobe 29, second endprobe 29).
Depth≤2 nonzero total 7627834 -> 7670034 (+42200; new nonzero +48213 (hangsynth157 48213),
gone nonzero -6013 (devsess39 4500 + push266 1513),
gone zero -0 B dirs,
new zero +1 dir (push267),
guard/ipa/muperfect delta 0,
net +42200).
Arithmetic: 7670034-7627834=42200
Arithmetic: 1366817058-1366774858=42200
Arithmetic: 1367139889-1367097689=42200
Arithmetic: 29-31=-2
Arithmetic: 6-7=-1
Arithmetic: 23-24=-1
DU nonzero total 1366774858 -> 1366817058 (+42200). All-phase du
total 1367097689 -> 1367139889 (+42200). Zero count 24 -> 23
(depth≤2; gone zero health208/release193, gone nonzero devsess39/push266, new zero push267, new nonzero hangsynth157).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS216 audit ABSENT at probe, logs 0, scratch ABSENT at census snapshot; snapshot-or-absent recorded, sibling may churn after. TMPIMAGE226 audit PRESENT at probe (21161 B, logs 7, scratch ABSENT). Status173 audit ABSENT, release194 PRESENT 30265, hangsynth157 ABSENT, health208 PRESENT 21447, photorec37 PRESENT 13012, push267 ABSENT at probe. No endprobe-added dirs in census log (29 -> 29); second endprobe 29.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T09:13:51+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.962h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 2.030h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.332h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.579h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.268h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 12.717h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 11.213h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.238h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.237h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.236h) |
| tmp/phase-hangsynth157 | 48213 | 48213 | 1 | 2026-12-12T09:12:34+02:00 | 2026-12-12T09:13:32+02:00 | ACTIVE briefed nonzero depth≤2 (<24h, 0.005h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.236h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 13.518h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.230h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.231h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 10.230h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 11.217h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.883h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.781h) |
| tmp/phase-push267 | 0 | 0 | 0 | 2026-12-12T09:11:58+02:00 | 2026-12-12T09:11:58+02:00 | ZERO (ACTIVE briefed <24h, 0.031h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.182h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.182h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.182h) |
| tmp/phase-status173 | 6681 | 6681 | 1 | 2026-12-12T09:05:39+02:00 | 2026-12-12T09:05:39+02:00 | ACTIVE briefed nonzero depth≤2 (<24h, 0.137h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.181h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.394h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.781h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.881h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.191h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release194, tmp/phase-health208, tmp/phase-assets216, tmp/phase-photorec37 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status173, tmp/phase-hangsynth157, tmp/phase-push267.
Endprobe churn: 0 29 -> 29 excl. own (listdir only, none added/removed, no sizes); second endprobe 29 excl. own at 09:14:06 (identical).
ASSETS216 sibling audit ABSENT at probe (logs 0, scratch ABSENT at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
 3 of 7 briefed slots excl. own at snapshot scan; endprobe 29 excl. own, second endprobe 29).
Nonzero depth≤2 total 7670034 B; nonzero `du -sb` total
1366817058 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367139889 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (14.140h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (13.518h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(11.283h old); touch newest 2026-12-11T19:50:13+02:00 (13.394h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T09:13:51+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE226/TMPIMAGE225/TMPRECLAIM1, re-timed live
at probe 2026-12-12T09:13:51+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE226 tokens
(untouched vs TMPIMAGE226); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 11.213 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 12.717 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 11.217 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T09:13:51+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 11.213h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 12.717h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 11.217h remaining). Live depth≤2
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
status173/release194/hangsynth157/health208/assets216/photorec37/push267/tmpimage227 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE226 hours 11.261/12.765/11.265 at its probe, TMPIMAGE225 hours 11.344/12.848/11.348 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage227.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7670034,
NONZERO_TOTAL_BYTES_DU 1366817058, ALL_PHASE_DU_TOTAL 1367139889,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 11.213/12.717/11.217,
prior 11.261/12.765/11.265,
prior2 11.344/12.848/11.348,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status173
tmp/phase-release194 tmp/phase-hangsynth157
tmp/phase-health208 tmp/phase-assets216
tmp/phase-photorec37 tmp/phase-push267
tmp/phase-tmpimage227
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-push267
tmp/stockxbl/xbl.elf,
delta arithmetic 7670034-7627834=42200,
1366817058-1366774858=42200, 1367139889-1367097689=42200,
29-31=-2, 6-7=-1, 23-24=-1,
7453732864, 7480999936,
-27267072, 48213, 6013, 4500, 1513, 42200, 14.140, 13.518, 13.394, 11.283,
30265, 21447, 13012, 21161, 48213, 6681,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage227-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage227/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage227-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage227-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage227-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage227-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage227.py`,
`logs/phase-tmpimage227-*.log`.
