# TMPIMAGE228 audit — `tmp/phase-*` census #228 (REPORT ONLY)
Lane TMPIMAGE228. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage228/` (census script, removed
at end, verified absent).
Logs: `logs/phase-tmpimage228-*.log`.
Harness: `scripts/test-tmpimage228.py`.
Sources read: `TMPIMAGE227-AUDIT.md` (29 dirs excl. own scan, 6 nonzero
  7670034 B depth≤2 / 1366817058 B du, 23 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 11.213h /
  drivers2 12.717h / pack10 11.217h remaining then at
  2026-12-12T09:13:51+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS217-AUDIT.md` sibling
  snapshot-or-absent (ABSENT at probe below, logs 0, scratch PRESENT).
Primary evidence: `logs/phase-tmpimage228-census.log` (probe
 2026-12-12T09:27:10+02:00, cutoff 2026-12-11T09:27:10+02:00;
 end listdir re-check in same log 2026-12-12T09:27:11+02:00,
 names/mtimes only, no sizes; second endprobe
 `logs/phase-tmpimage228-endprobe.log` 2026-12-12T09:27:21+02:00).
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status173 audit PRESENT 51137 logs 3 scratch ABSENT;
release195 audit ABSENT logs 0 scratch ABSENT;
hangsynth157 audit ABSENT logs 1 scratch PRESENT;
shafix88 audit ABSENT logs 3 scratch PRESENT;
assets217 audit ABSENT logs 0 scratch PRESENT;
stockready42 audit ABSENT logs 0 scratch ABSENT;
push268 audit ABSENT logs 0 scratch ABSENT;
tmpimage228 audit ABSENT logs 1 scratch PRESENT;
tmpimage227 audit PRESENT 20699 logs 7 scratch ABSENT.
ACTIVE_NAMES phase-status173 phase-release195 phase-hangsynth157 phase-shafix88 phase-assets217 phase-stockready42 phase-push268 phase-tmpimage228.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 3 of 7 briefed slots excl. own (phase-hangsynth157, phase-shafix88, phase-assets217 present; phase-status173, phase-release195, phase-stockready42, phase-push268 no dir at snapshot).
Own `phase-tmpimage228` excluded from counts.
Churn TMPIMAGE227 probe (2026-12-12T09:13:51+02:00) -> this probe scan (2026-12-12T09:27:10+02:00):
`phase-status173`, `phase-push267` dirs gone vs TMPIMAGE227 census;
`phase-assets217`, `phase-shafix88` dirs new at census snapshot scan vs TMPIMAGE227 census (next-generation/concurrent lanes);
guard trio + ipa + muperfect unchanged;
ASSETS217 audit ABSENT at probe (logs 0, scratch PRESENT); snapshot-or-absent, may churn after probe — snapshot only.
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T09:27:10+02:00 -> 2026-12-12T09:27:11+02:00: dir list 29 -> 29 excl. own (0, listdir only, no sizes; none added/removed);
second endprobe 2026-12-12T09:27:21+02:00 shows 29 excl. own (phase-release195 new, phase-hangsynth157 gone; release195 logs 1, shafix88 audit 4661 logs 3, assets217 logs 2 then) — volatile churn after probe, snapshot above governs.
Endprobe siblings at census endprobe: dir list identical 29; sibling audits status173 51137, release195 ABSENT, hangsynth157 ABSENT, shafix88 ABSENT, assets217 ABSENT, stockready42 ABSENT, push268 ABSENT, tmpimage227 20699 on recheck.
Disk watch: census-live DF_FREE_LIVE 7440330752 at probe
(census log). TMPIMAGE227 probe token 7453732864.
Arithmetic: 7440330752-7453732864=-13402112
Arithmetic: 7440093184-7440330752=-237568
Arithmetic: 7663353-7670034=-6681
Arithmetic: 1366810377-1366817058=-6681
Arithmetic: 1367133208-1367139889=-6681
Arithmetic: 29-29=0
Arithmetic: 5-6=-1
Arithmetic: 24-23=1
Arithmetic: 0-6681=-6681
Arithmetic: 6681-6681=0
Arithmetic: 7670034-6681+0=7663353
Arithmetic: 11997+1668659+48213+117808+5816676=7663353
Arithmetic: 430722241+929689528+48213+117808+6232587=1366810377
Arithmetic: 1366810377+322831=1367133208
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE227 probe by -13402112 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7440330752 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7663353
- NONZERO_TOTAL_BYTES_DU 1366810377
- ALL_PHASE_DU_TOTAL 1367133208
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7440330752
- DF_FREE_END 7440093184

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-227 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2, `phase-assets217` briefed zero, `phase-shafix88` briefed zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage228` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status173/release195/hangsynth157/shafix88/assets217/stockready42/push268 + own — tmp/phase-status173 tmp/phase-release195 tmp/phase-hangsynth157 tmp/phase-shafix88 tmp/phase-assets217 tmp/phase-stockready42 tmp/phase-push268 tmp/phase-tmpimage228 — 3 of 7 briefed present at snapshot scan: hangsynth157, shafix88, assets217);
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

## Delta vs TMPIMAGE227

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE227:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE227 census scan: `phase-status173`, `phase-push267`.
New at census snapshot scan: `phase-assets217`, `phase-shafix88`.
Phase dirs excl. own 29 -> 29 (0; +2 new (assets217, shafix88) -2 gone (status173, push267) = 0; scan snapshot 29, endprobe 29, second endprobe 29).
Depth≤2 nonzero total 7670034 -> 7663353 (-6681; new nonzero +0 (assets217 0 + shafix88 0),
gone nonzero -6681 (status173 6681),
gone zero -0 B dirs,
new zero +2 dirs (assets217, shafix88),
guard/ipa/muperfect delta 0,
net -6681).
Arithmetic: 7663353-7670034=-6681
Arithmetic: 1366810377-1366817058=-6681
Arithmetic: 1367133208-1367139889=-6681
Arithmetic: 29-29=0
Arithmetic: 5-6=-1
Arithmetic: 24-23=1
DU nonzero total 1366817058 -> 1366810377 (-6681). All-phase du
total 1367139889 -> 1367133208 (-6681). Zero count 23 -> 24
(depth≤2; gone zero push267, gone nonzero status173, new zero assets217/shafix88).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS217 audit ABSENT at probe, logs 0, scratch PRESENT at census snapshot; snapshot-or-absent recorded, sibling may churn after. TMPIMAGE227 audit PRESENT at probe (20699 B, logs 7, scratch ABSENT). Status173 audit PRESENT 51137, release195 ABSENT, hangsynth157 ABSENT, shafix88 ABSENT, stockready42 ABSENT, push268 ABSENT at probe. No endprobe-added dirs in census log (29 -> 29); second endprobe 29.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T09:27:10+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.184h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 2.253h) |
| tmp/phase-assets217 | 0 | 0 | 0 | 2026-12-12T09:27:07+02:00 | 2026-12-12T09:27:07+02:00 | ZERO (ACTIVE briefed <24h, 0.001h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.554h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.801h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.490h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 12.495h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 10.991h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.460h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.459h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.458h) |
| tmp/phase-hangsynth157 | 48213 | 48213 | 1 | 2026-12-12T09:12:34+02:00 | 2026-12-12T09:13:32+02:00 | ACTIVE briefed nonzero depth≤2 (<24h, 0.227h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.458h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 13.740h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.452h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.454h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 10.452h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 10.995h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.105h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.003h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.404h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.404h) |
| tmp/phase-shafix88 | 0 | 0 | 0 | 2026-12-12T09:26:46+02:00 | 2026-12-12T09:26:46+02:00 | ZERO (ACTIVE briefed <24h, 0.007h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.404h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.403h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.616h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.003h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.104h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.413h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status173, tmp/phase-release195, tmp/phase-stockready42, tmp/phase-push268 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-hangsynth157, tmp/phase-shafix88, tmp/phase-assets217.
Endprobe churn: 0 29 -> 29 excl. own (listdir only, none added/removed, no sizes); second endprobe 29 excl. own at 09:27:21 (release195 new, hangsynth157 gone, volatile).
ASSETS217 sibling audit ABSENT at probe (logs 0, scratch PRESENT at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 3 of 7 briefed slots excl. own at snapshot scan; endprobe 29 excl. own, second endprobe 29).
Nonzero depth≤2 total 7663353 B; nonzero `du -sb` total
1366810377 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367133208 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (14.362h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (13.740h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(11.505h old); touch newest 2026-12-11T19:50:13+02:00 (13.616h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T09:27:10+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE227/TMPIMAGE226/TMPRECLAIM1, re-timed live
at probe 2026-12-12T09:27:10+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE227 tokens
(untouched vs TMPIMAGE227); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 10.991 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 12.495 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 10.995 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T09:27:10+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 10.991h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 12.495h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 10.995h remaining). Live depth≤2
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
status173/release195/hangsynth157/shafix88/assets217/stockready42/push268/tmpimage228 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE227 hours 11.213/12.717/11.217 at its probe, TMPIMAGE226 hours 11.261/12.765/11.265 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage228.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7663353,
NONZERO_TOTAL_BYTES_DU 1366810377, ALL_PHASE_DU_TOTAL 1367133208,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 10.991/12.495/10.995,
prior 11.213/12.717/11.217,
prior2 11.261/12.765/11.265,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status173
tmp/phase-release195 tmp/phase-hangsynth157
tmp/phase-shafix88 tmp/phase-assets217
tmp/phase-stockready42 tmp/phase-push268
tmp/phase-tmpimage228
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets217
tmp/stockxbl/xbl.elf,
delta arithmetic 7663353-7670034=-6681,
1366810377-1366817058=-6681, 1367133208-1367139889=-6681,
29-29=0, 5-6=-1, 24-23=1,
7440330752, 7453732864,
-13402112, 6681, 51137, 20699, 14.362, 13.740, 13.616, 11.505,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage228-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage228/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage228-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage228-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage228-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage228-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage228.py`,
`logs/phase-tmpimage228-*.log`.
