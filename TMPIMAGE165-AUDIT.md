# TMPIMAGE165 audit — `tmp/phase-*` census #165 (REPORT ONLY)

Lane TMPIMAGE165. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage165/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage165-*.log`.
Harness: `scripts/test-tmpimage165.py`.

Sources read: `TMPIMAGE164-AUDIT.md` (29 dirs excl. own, 5 nonzero
7621522 B depth≤2 / 1366768546 B du, 24 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 13.241h /
drivers2 14.745h / pack10 13.245h remaining then at
2026-12-12T07:12:10+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS158-AUDIT.md` sibling
snapshot-or-absent (PRESENT 53110 B at probe and at endprobe
this lane, logs 5, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage165-census.log` (probe
2026-12-12T07:14:05+02:00, cutoff 2026-12-11T07:14:05+02:00;
end listdir re-check in same log 2026-12-12T07:14:05+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status132 audit ABSENT logs 1 scratch PRESENT;
release137 audit PRESENT 27027 logs 6 scratch ABSENT;
hangsynth120 audit ABSENT logs 1 scratch PRESENT
(root `HANGSYNTH120-AUDIT.md` ABSENT, `acpi/HANGSYNTH120-AUDIT.md` PRESENT 74780);
health159 audit ABSENT logs 16 scratch PRESENT;
assets158 audit PRESENT 53110 logs 5 scratch ABSENT;
stocksess28 audit PRESENT 13664 logs 5 scratch ABSENT;
push221 audit PRESENT 4617 logs 4 scratch ABSENT;
tmpimage165 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status132 phase-release137 phase-hangsynth120 phase-health159 phase-assets158 phase-stocksess28 phase-push221 phase-tmpimage165.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (hangsynth120 present 39847 B, health159 present 0 B, status132 present 5603 B; release137/assets158/stocksess28/push221 no dir at snapshot).
Own `phase-tmpimage165` excluded from counts.
Churn TMPIMAGE164 probe (07:12:10) -> this probe scan (07:14:05):
`phase-push221`, `phase-shafix78`, `phase-status131` gone vs TMPIMAGE164 census;
`phase-hangsynth120`, `phase-health159`, `phase-push222`, `phase-status132` dirs new at census snapshot vs TMPIMAGE164 census;
guard trio + ipa + muperfect unchanged;
ASSETS158 audit PRESENT at probe (logs 5, scratch ABSENT) and at endprobe (logs 5, scratch ABSENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:14:05 -> 07:14:05: dir list none (30 -> 30 excl. own, listdir only, no new/gone);
sibling snapshots identical at probe vs endprobe (status132/release137/hangsynth120/health159/assets158/stocksess28/push221/tmpimage165 identical audit/logs/scratch).

Disk watch: census-live DF_FREE_LIVE 7844392960 at probe
(census log). TMPIMAGE164 probe token 7852814336, TMPIMAGE163 probe token 7866617856, TMPIMAGE162 probe token 7867883520 carried here in arithmetic.
Arithmetic: 7844392960-7852814336=-8421376
Arithmetic: 7844392960-7866617856=-22224896
Arithmetic: 7844392960-7867883520=-23490560
Live free vs TMPIMAGE164 probe by -8421376 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7844392960 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7660590
- NONZERO_TOTAL_BYTES_DU 1366807614
- ALL_PHASE_DU_TOTAL 1367130445
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7844392960

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-164 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage165` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status132/release137/hangsynth120/health159/assets158/stocksess28/push221 + own — status132/hangsynth120/health159 present scratch, release137/assets158/stocksess28/push221 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa and unbriefed phase-push222, not briefed ACTIVE this lane; phase-status132 briefed ACTIVE and present; phase-release137 briefed ACTIVE but no dir at snapshot; phase-hangsynth120 briefed ACTIVE and present; phase-health159 briefed ACTIVE and present; phase-assets158 briefed ACTIVE but no dir at snapshot; phase-stocksess28 briefed ACTIVE but no dir at snapshot; phase-push221 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE164

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE164:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE164 census scan: `phase-push221`, `phase-shafix78`, `phase-status131`.
New at census snapshot scan: `phase-hangsynth120`, `phase-health159`, `phase-push222`, `phase-status132`.
Changed: none continuing (guard/ipa/muperfect/assets156 unchanged).
Phase dirs excl. own 29 -> 30 (+1; +4 new -3 gone = +1; scan snapshot 30, endprobe 30).
Depth≤2 nonzero total 7621522 -> 7660590 (+39068; gone nonzero -6382 (phase-push221 0 + phase-shafix78 0 + phase-status131 6382),
new nonzero +45450 (phase-hangsynth120 39847 + phase-health159 0 + phase-push222 0 + phase-status132 5603),
continuing changed 0,
guard/ipa/muperfect delta 0,
net +39068).
Arithmetic: 7660590-7621522=39068
Arithmetic: 1366807614-1366768546=39068
Arithmetic: 1367130445-1367091377=39068
Arithmetic: 30-29=1
Arithmetic: 6-5=1
Arithmetic: 24-24=0
Arithmetic: 45450-6382=39068
Arithmetic: 39847+5603=45450
Arithmetic: 0+0+6382=6382
Arithmetic: 7621522-6382=7615140
Arithmetic: 7615140+45450=7660590
Arithmetic: 1366768546-6382=1366762164
Arithmetic: 1366762164+45450=1366807614
Arithmetic: 1367091377-6382=1367086995
Arithmetic: 1367086995+45450=1367130445
Arithmetic: 11997+1668659+39847+117808+5816676+5603=7660590
Arithmetic: 430722241+929689528+39847+117808+6232587+5603=1366807614
Arithmetic: 1366807614+322831=1367130445
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
DU nonzero total 1366768546 -> 1366807614 (+39068). All-phase du
total 1367091377 -> 1367130445 (+39068). Zero count 24 -> 24
(depth≤2; gone zero push221/shafix78, new zero health159/push222, gone nonzero status131, new nonzero hangsynth120/status132).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS158 audit PRESENT at probe and endprobe, scratch ABSENT at both; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:14:05. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.966h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.034h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.336h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.583h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.272h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.713h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.209h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.241h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.241h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.240h) |
| tmp/phase-hangsynth120 | 39847 | 39847 | 1 | 2026-12-12T07:13:03+02:00 | 2026-12-12T07:13:11+02:00 | ACTIVE briefed (<24h, 0.015h; new) |
| tmp/phase-health159 | 0 | 0 | 0 | 2026-12-12T07:13:43+02:00 | 2026-12-12T07:13:43+02:00 | ACTIVE briefed (<24h, 0.006h; new) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.240h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.522h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.234h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.235h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.234h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.213h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.887h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.785h) |
| tmp/phase-push222 | 0 | 0 | 0 | 2026-12-12T07:14:03+02:00 | 2026-12-12T07:14:03+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.000h; new unbriefed) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.186h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.186h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.185h) |
| tmp/phase-status132 | 5603 | 5603 | 1 | 2026-12-12T07:13:10+02:00 | 2026-12-12T07:13:10+02:00 | ACTIVE briefed (<24h, 0.015h; new) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.185h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.398h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.785h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.885h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.195h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release137 tmp/phase-assets158 tmp/phase-stocksess28 tmp/phase-push221 no dir at snapshot scan.
Endprobe churn: none 30 -> 30 excl. own (listdir only); sibling snapshots identical probe vs endprobe.
ASSETS158 sibling audit PRESENT at probe and at endprobe (logs 5, scratch ABSENT at both); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7660590 B; nonzero `du -sb` total
1366807614 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367130445 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.144h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.522h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.287h old); touch newest 2026-12-11T19:50:13+02:00 (11.398h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:14:05+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE164/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:14:05+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE164 tokens
(untouched vs TMPIMAGE164); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.209 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.713 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.213 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:14:05+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.209h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.713h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.213h remaining). Live depth≤2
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
status132/release137/hangsynth120/health159/assets158/stocksess28/push221/tmpimage165 unless superseded explicitly); G4 path ≠ tmp/stockxbl
and tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.
Token: reclaim-after-crossings+G1..G6

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(ipa 19:42:46, touch 19:50:13, then fd10/pack10 20:26,
checkfix 20:39, winhostspec 21:20, drivers2 guard 21:56) —
re-census then. Prior TMPIMAGE164 hours 13.241/14.745/13.245 at
its probe, TMPIMAGE163 hours 13.275/14.779/13.278, TMPIMAGE162 hours 13.307/14.812/13.311 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage165.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7660590,
NONZERO_TOTAL_BYTES_DU 1366807614, ALL_PHASE_DU_TOTAL 1367130445,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.209/14.713/13.213,
prior 13.241/14.745/13.245,
prior 13.275/14.779/13.278,
prior 13.307/14.812/13.311,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status132
tmp/phase-release137 tmp/phase-hangsynth120
tmp/phase-health159 tmp/phase-assets158
tmp/phase-stocksess28 tmp/phase-push221
tmp/phase-tmpimage165
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-push222
tmp/phase-shafix78 tmp/phase-push221 tmp/phase-status131
tmp/stockxbl/xbl.elf,
delta arithmetic 7660590-7621522=39068,
1366807614-1366768546=39068, 1367130445-1367091377=39068,
30-29=1, 6-5=1, 24-24=0,
7844392960, 7852814336, 7866617856, 7867883520,
39068, 45450, 6382, -8421376,
12.144, 11.522, 11.398, 9.287,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage165-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage165/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage165-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage165-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage165-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage165-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage165.py`,
`logs/phase-tmpimage165-*.log`.
