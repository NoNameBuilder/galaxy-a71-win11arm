# TMPIMAGE98 audit — `tmp/phase-*` census #98 (REPORT ONLY)

Lane TMPIMAGE98. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage98/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage98-*.log`. Harness:
`scripts/test-tmpimage98.py`.

Sources read: `TMPIMAGE97-AUDIT.md` (29 dirs excl. own, 7 nonzero
7619323 B depth≤2 / 1366766347 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.199h /
drivers2 16.703h / pack10 15.203h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS98-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 18977 B,
logs 8, scratch ABSENT; at TMPIMAGE97 probe it was ABSENT).
Primary evidence: `logs/phase-tmpimage98-census.log` (probe
2026-12-12T05:15:44+02:00, cutoff 2026-12-11T05:15:44+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status86 audit ABSENT logs 1 scratch PRESENT;
status85 audit PRESENT 47711 logs 3 scratch ABSENT;
release80 audit ABSENT logs 0 scratch ABSENT;
release79 audit PRESENT 28373 logs 5 scratch ABSENT;
hangsynth77 audit ABSENT logs 1 scratch ABSENT;
health108 audit PRESENT 16653 logs 16 scratch PRESENT;
health107 audit PRESENT 18405 logs 18 scratch ABSENT;
assets98 audit PRESENT 18977 logs 8 scratch ABSENT;
assets97 audit PRESENT 18202 logs 8 scratch ABSENT;
devsess15 audit ABSENT logs 1 scratch PRESENT;
push179 audit ABSENT logs 0 scratch PRESENT;
push178 audit PRESENT 4176 logs 2 scratch ABSENT;
tmpimage98 audit ABSENT logs 1 scratch PRESENT;
tmpimage97 audit PRESENT 19356 logs 6 scratch ABSENT;
tmpimage96 audit PRESENT 19676 logs 6 scratch ABSENT;
pitgate13 audit PRESENT 8790 logs 6 scratch ABSENT;
stocksess14 audit PRESENT 11837 logs 5 scratch ABSENT.
ACTIVE_NAMES phase-assets98 phase-devsess15 phase-hangsynth77
phase-health108 phase-push179 phase-release80 phase-status86
phase-tmpimage98.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
4 of 7 briefed excl. own (status86 0 ACTIVE briefed;
health108 17757 ACTIVE briefed;
devsess15 5425 ACTIVE briefed;
push179 3545 ACTIVE briefed;
release80 no dir at snapshot (audit ABSENT, logs 0);
hangsynth77 no dir at snapshot (audit ABSENT, logs 1);
assets98 no dir at snapshot (audit PRESENT 18977)).
Own `phase-tmpimage98` excluded from counts.
Churn TMPIMAGE97 probe (05:14:41) -> this probe (05:15:44):
`phase-assets98` 3039 B, `phase-pitgate13` 40 B,
`phase-push178` 0 B dirs gone;
new `phase-devsess15` 5425 B, `phase-push179` 3545 B,
`phase-status86` 0 B; `phase-health108` 1104 -> 17757 B (+16653).
Churn volatile during census minutes — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8242954240 at probe
(census log). TMPIMAGE97 probe token 8245940224, TMPIMAGE96 probe token 8254791680, TMPIMAGE95 probe token 8260595712, TMPIMAGE94 probe token 8264593408, TMPIMAGE93 probe token 8272564224, TMPIMAGE92 probe token 8273416192, ASSETS96 start token 8269012992, ASSETS96 end token 8262897664, ASSETS95 start token 8267870208, ASSETS95 end token 8267149312, ASSETS98 start token 8247971840, ASSETS98 end token 8245596160 carried here in arithmetic.
Arithmetic: 8242954240-8245940224=-2985984
Arithmetic: 8242954240-8254791680=-11837440
Arithmetic: 8242954240-8260595712=-17641472
Arithmetic: 8242954240-8264593408=-21639168
Arithmetic: 8242954240-8272564224=-29609984
Arithmetic: 8242954240-8273416192=-30461952
Arithmetic: 8242954240-8269012992=-26058752
Arithmetic: 8242954240-8262897664=-19943424
Arithmetic: 8242954240-8267870208=-24915968
Arithmetic: 8242954240-8267149312=-24195072
Arithmetic: 8242954240-8247971840=-5017600
Arithmetic: 8242954240-8245596160=-2641920
Live free below TMPIMAGE97 probe by 2985984 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8242954240 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7641867
- NONZERO_TOTAL_BYTES_DU 1366788891
- ALL_PHASE_DU_TOTAL 1367111722
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-97 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage98` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status86/release80/hangsynth77/health108/assets98/devsess15/push179 + own — present as dir at snapshot: status86 0, health108 17757, devsess15 5425, push179 3545);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa,
not briefed ACTIVE this lane; assets98/pitgate13/push178
gone vs TMPIMAGE97, devsess15/push179/status86 new).

## Delta vs TMPIMAGE97

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE97:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE97 snapshot: `tmp/phase-assets98` 3039,
`tmp/phase-pitgate13` 40, `tmp/phase-push178` 0.
New at census snapshot: `phase-devsess15` 5425,
`phase-push179` 3545, `phase-status86` 0.
Phase dirs excl. own 29 -> 29 (0; -3 gone +3 new = 0).
Depth≤2 nonzero total 7619323 -> 7641867 (+22544; new nonzero +8970,
health108 growth +16653, gone assets98/pitgate13/push178 -3079,
net +22544).
Arithmetic: 5425+3545=8970
Arithmetic: 17757-1104=16653
Arithmetic: 3039+40+0=3079
Arithmetic: 5425+3545+16653=25623
Arithmetic: 25623-3079=22544
Arithmetic: 7641867-7619323=22544
Arithmetic: 1366788891-1366766347=22544
Arithmetic: 1367111722-1367089178=22544
Arithmetic: 29-29=0
Arithmetic: 7-7=0
Arithmetic: 22-22=0
Arithmetic: 5425+11997+1668659+17757+117808+5816676+3545=7641867
Arithmetic: 5425+430722241+929689528+17757+117808+6232587+3545=1366788891
Arithmetic: 1366788891+322831=1367111722
DU nonzero total 1366766347 -> 1366788891 (+22544). All-phase du
total 1367089178 -> 1367111722 (+22544). Zero count 22 -> 22
(depth≤2; gone zero push178, new zero status86,
new nonzero devsess15/push179).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:15:44. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-devsess15 | 5425 | 5425 | 1 | 2026-12-12T05:15:27+02:00 | 2026-12-12T05:15:27+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.685h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.181h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health108 | 17757 | 17757 | 2 | 2026-12-12T05:15:42+02:00 | 2026-12-12T05:15:42+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.549h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.185h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push179 | 3545 | 3545 | 2 | 2026-12-12T05:15:38+02:00 | 2026-12-12T05:15:38+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status86 | 0 | 0 | 0 | 2026-12-12T05:15:06+02:00 | 2026-12-12T05:15:06+02:00 | ACTIVE briefed (briefed in-flight; ZERO depth≤2) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
status86/health108/devsess15/push179 at snapshot).
Nonzero depth≤2 total 7641867 B; nonzero `du -sb` total
1366788891 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367111722 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.549h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.315h old); touch newest 2026-12-11T19:50:13+02:00 (9.425h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:15:44+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE97/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:15:44 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE97 tokens
(untouched vs TMPIMAGE97); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.181 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.685 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.185 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:15:44+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.181h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.685h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.185h). Live depth≤2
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
status86/release80/hangsynth77/health108/assets98/devsess15/push179/tmpimage98 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE97 hours 15.199/16.703/15.203 at
its probe, TMPIMAGE96 hours 15.218/16.722/15.222 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage98.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7641867,
NONZERO_TOTAL_BYTES_DU 1366788891, ALL_PHASE_DU_TOTAL 1367111722,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.181/16.685/15.185,
prior 15.199/16.703/15.203, 15.218/16.722/15.222,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status86
tmp/phase-release80 tmp/phase-hangsynth77
tmp/phase-health108 tmp/phase-assets98
tmp/phase-devsess15 tmp/phase-push179
tmp/phase-tmpimage98 tmp/phase-tmpimage97
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-pitgate13 tmp/phase-push178
tmp/stockxbl/xbl.elf,
delta arithmetic 7641867-7619323=22544,
1366788891-1366766347=22544, 1367111722-1367089178=22544,
29-29=0, 7-7=0, 22-22=0,
5425+3545=8970, 17757-1104=16653, 3039+40+0=3079, 5425+3545+16653=25623, 25623-3079=22544,
8242954240, 8245940224, 8254791680, 8260595712, 8264593408, 8272564224, 8273416192, 8269012992, 8262897664, 8267870208, 8267149312, 8247971840, 8245596160,
47711, 28373, 16653, 18977, 19356, 19676, 18202, 18405, 4176, 8790, 11837, 5425, 3545, 17757, 8970, 3079, 25623, 22544, 3039, 40, 9.549, 9.425, 7.315,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage98-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage98/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage98-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage98-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage98-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage98-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage98.py`,
`logs/phase-tmpimage98-*.log`.
