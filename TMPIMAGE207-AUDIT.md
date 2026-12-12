# TMPIMAGE207 audit — `tmp/phase-*` census #207 (REPORT ONLY)
Lane TMPIMAGE207. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage207/` (census script, removed
at end, verified absent).
Logs: `logs/phase-tmpimage207-*.log`.
Harness: `scripts/test-tmpimage207.py`.
Sources read: `TMPIMAGE206-AUDIT.md` (29 dirs excl. own, 6 nonzero
 7630036 B depth≤2 / 1366777060 B du, 23 zero, stale 0,
 stockxbl keeper 4194304 B; HOLD trio fd10 11.964h /
 drivers2 13.468h / pack10 11.968h remaining then at
 2026-12-12T08:28:46+02:00 probe, crossings TODAY
 2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
 drivers2 / 2026-12-12T20:26:51+02:00 pack10,
 conditional 1366644356 B), `ASSETS200-AUDIT.md` sibling
 snapshot-or-absent (PRESENT at probe 25161 B, logs 9, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage207-census.log` (probe
 2026-12-12T08:30:56+02:00, cutoff 2026-12-11T08:30:56+02:00;
 end listdir re-check in same log 2026-12-12T08:30:57+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count):
status160 audit ABSENT logs 1 scratch PRESENT;
release176 audit PRESENT 30402 logs 6 scratch ABSENT;
hangsynth146 audit ABSENT logs 1 scratch PRESENT;
shafix84 audit PRESENT 7583 logs 6 scratch ABSENT;
assets201 audit ABSENT logs 3 scratch PRESENT;
stocksess36 audit ABSENT logs 2 scratch PRESENT;
push253 audit ABSENT logs 1 scratch PRESENT;
tmpimage207 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status160 phase-release176 phase-hangsynth146 phase-shafix84 phase-assets201 phase-stocksess36 phase-push253 phase-tmpimage207.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 5 of 7 briefed slots excl. own (assets201, hangsynth146, push253, status160, stocksess36 present; release176, shafix84 no dir at snapshot).
Own `phase-tmpimage207` excluded from counts.
Churn TMPIMAGE206 probe (2026-12-12T08:28:46+02:00) -> this probe scan (2026-12-12T08:30:56+02:00):
`phase-push252`, `phase-release175`, `phase-status159` dirs gone vs TMPIMAGE206 census;
`phase-assets201`, `phase-hangsynth146`, `phase-health193`, `phase-push253`, `phase-status160`, `phase-stocksess36` dirs new at census snapshot vs TMPIMAGE206 census;
guard trio + ipa + muperfect unchanged;
ASSETS200 audit PRESENT at probe (25161 B, logs 9, scratch ABSENT) and at endprobe (25161 B, logs 9, scratch ABSENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T08:30:56+02:00 -> 2026-12-12T08:30:57+02:00: dir list 32 -> 32 excl. own (+0, listdir only, no sizes);
sibling snapshots probe vs endprobe identical (all stems identical).
Endprobe siblings: status160 audit ABSENT logs 1 scratch PRESENT; release176 audit PRESENT 30402 logs 6 scratch ABSENT; hangsynth146 audit ABSENT logs 1 scratch PRESENT; shafix84 audit PRESENT 7583 logs 6 scratch ABSENT; assets201 audit ABSENT logs 3 scratch PRESENT; stocksess36 audit ABSENT logs 2 scratch PRESENT; push253 audit ABSENT logs 1 scratch PRESENT; tmpimage207 audit ABSENT logs 1 scratch PRESENT.
Disk watch: census-live DF_FREE_LIVE 7583326208 at probe
(census log). TMPIMAGE206 probe token 7554146304.
Arithmetic: 7583326208-7554146304=29179904
Arithmetic: 7728727-7630036=98691
Arithmetic: 1366875751-1366777060=98691
Arithmetic: 1367198582-1367099891=98691
Arithmetic: 32-29=3
Arithmetic: 7-6=1
Arithmetic: 25-23=2
Arithmetic: 7630036-14896+113587=7728727
Arithmetic: 8867+6029=14896
Arithmetic: 2996+103647+6944=113587
Arithmetic: 11997+1668659+117808+5816676+6944+2996+103647=7728727
Arithmetic: 430722241+929689528+117808+6232587+6944+2996+103647=1366875751
Arithmetic: 1366875751+322831=1367198582
Live free vs TMPIMAGE206 probe by 29179904 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7583326208 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 32
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7728727
- NONZERO_TOTAL_BYTES_DU 1366875751
- ALL_PHASE_DU_TOTAL 1367198582
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7583326208

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-206 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2, and briefed present push253/stocksess36 zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage207` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status160/release176/hangsynth146/shafix84/assets201/stocksess36/push253 + own — assets201/hangsynth146/push253/status160/stocksess36 present, release176/shafix84 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-health193).

## Delta vs TMPIMAGE206

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE206:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE206 census scan: `phase-push252`, `phase-release175`, `phase-status159`.
New at census snapshot scan: `phase-assets201`, `phase-hangsynth146`, `phase-health193`, `phase-push253`, `phase-status160`, `phase-stocksess36`.
Changed continuing: guard/ipa/muperfect delta 0.
Phase dirs excl. own 29 -> 32 (+3; +6 new (assets201, hangsynth146, health193, push253, status160, stocksess36) -3 gone (push252, release175, status159) = +3; scan snapshot 32, endprobe 32).
Depth≤2 nonzero total 7630036 -> 7728727 (+98691; gone nonzero -14896 (release175 8867, status159 6029),
new nonzero +113587 (assets201 2996, hangsynth146 103647, status160 6944),
changed continuing 0,
gone zero -1 dir (phase-push252),
new zero +3 dirs (phase-health193, phase-push253, phase-stocksess36),
guard/ipa/muperfect delta 0,
net +98691).
Arithmetic: 7728727-7630036=98691
Arithmetic: 1366875751-1366777060=98691
Arithmetic: 1367198582-1367099891=98691
Arithmetic: 32-29=3
Arithmetic: 7-6=1
Arithmetic: 25-23=2
Arithmetic: 7630036-14896+113587=7728727
DU nonzero total 1366777060 -> 1366875751 (+98691). All-phase du
total 1367099891 -> 1367198582 (+98691). Zero count 23 -> 25
(depth≤2; gone zero push252, new zero health193/push253/stocksess36, gone nonzero release175/status159, new nonzero assets201/hangsynth146/status160).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS200 audit PRESENT at probe and at endprobe, scratch ABSENT at both census snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T08:30:56+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.247h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.315h) |
| tmp/phase-assets201 | 2996 | 2996 | 1 | 2026-12-12T08:30:42+02:00 | 2026-12-12T08:30:42+02:00 | ACTIVE briefed (<24h, 0.004h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.616h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.864h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.552h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.432h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 11.928h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.522h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.522h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.521h) |
| tmp/phase-hangsynth146 | 103647 | 103647 | 2 | 2026-12-12T08:30:41+02:00 | 2026-12-12T08:30:41+02:00 | ACTIVE briefed (<24h, 0.004h) |
| tmp/phase-health193 | 0 | 0 | 0 | 2026-12-12T08:30:31+02:00 | 2026-12-12T08:30:31+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.007h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.521h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.803h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.515h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.516h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.515h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 11.932h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.168h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.066h) |
| tmp/phase-push253 | 0 | 0 | 0 | 2026-12-12T08:30:53+02:00 | 2026-12-12T08:30:53+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.001h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.467h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.467h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.466h) |
| tmp/phase-status160 | 6944 | 6944 | 1 | 2026-12-12T08:29:48+02:00 | 2026-12-12T08:29:48+02:00 | ACTIVE briefed (<24h, 0.019h) |
| tmp/phase-stocksess36 | 0 | 0 | 0 | 2026-12-12T08:30:53+02:00 | 2026-12-12T08:30:53+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.001h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.466h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.679h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.066h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.166h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.476h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release176 tmp/phase-shafix84 no dir at snapshot scan.
Endprobe churn: +0 32 -> 32 excl. own (listdir only); sibling snapshots probe vs endprobe identical.
ASSETS200 sibling audit PRESENT at probe and at endprobe (25161 B, logs 9, scratch ABSENT at both census snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 32 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
 5 of 7 briefed slots excl. own at snapshot scan; endprobe 32 excl. own).
Nonzero depth≤2 total 7728727 B; nonzero `du -sb` total
1366875751 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367198582 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (13.425h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.803h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(10.568h old); touch newest 2026-12-11T19:50:13+02:00 (12.679h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:30:56+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE206/TMPIMAGE205/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:30:56+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE206 tokens
(untouched vs TMPIMAGE206); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 11.928 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.432 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 11.932 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:30:56+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 11.928h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.432h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 11.932h remaining). Live depth≤2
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
status160/release176/hangsynth146/shafix84/assets201/stocksess36/push253/tmpimage207 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
checkfix 20:39:06, winhostspec 21:20:57, drivers2 guard 21:56:52) —
re-census then. Prior TMPIMAGE206 hours 11.964/13.468/11.968 at its probe, TMPIMAGE205 hours 11.994/13.498/11.998 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage207.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 32, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7728727,
NONZERO_TOTAL_BYTES_DU 1366875751, ALL_PHASE_DU_TOTAL 1367198582,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 11.928/13.432/11.932,
prior 11.964/13.468/11.968,
prior 11.994/13.498/11.998,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status160
tmp/phase-release176 tmp/phase-hangsynth146
tmp/phase-shafix84 tmp/phase-assets201
tmp/phase-stocksess36 tmp/phase-push253
tmp/phase-tmpimage207
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health193
tmp/phase-push252 tmp/phase-release175 tmp/phase-status159
tmp/phase-assets201 tmp/phase-hangsynth146 tmp/phase-health193 tmp/phase-push253 tmp/phase-status160 tmp/phase-stocksess36
tmp/stockxbl/xbl.elf,
delta arithmetic 7728727-7630036=98691,
1366875751-1366777060=98691, 1367198582-1367099891=98691,
32-29=3, 7-6=1, 25-23=2,
7583326208, 7554146304,
29179904, 98691, 13.425, 12.803, 12.679, 10.568,
25161, 30402, 7583, 2996, 103647, 6944, 8867, 6029,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage207-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage207/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage207-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage207-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage207-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage207-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage207.py`,
`logs/phase-tmpimage207-*.log`.
