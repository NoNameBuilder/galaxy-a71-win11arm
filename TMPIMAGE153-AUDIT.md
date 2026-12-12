# TMPIMAGE153 audit — `tmp/phase-*` census #153 (REPORT ONLY)

Lane TMPIMAGE153. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage153/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage153-*.log`.
Harness: `scripts/test-tmpimage153.py`.

Sources read: `TMPIMAGE152-AUDIT.md` (28 dirs excl. own, 6 nonzero
7644037 B depth≤2 / 1366791061 B du, 22 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 13.565h /
drivers2 15.069h / pack10 13.569h remaining then at
2026-12-12T06:52:43+02:00, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS148-AUDIT.md` sibling
snapshot-or-absent (ABSENT at probe and at endprobe this lane,
logs 3, scratch PRESENT at census snapshot; see below).
Primary evidence: `logs/phase-tmpimage153-census.log` (probe
2026-12-12T06:54:06+02:00, cutoff 2026-12-11T06:54:06+02:00;
end listdir re-check in same log 2026-12-12T06:54:07+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status124 audit PRESENT 54135 logs 2 scratch PRESENT;
release126 audit PRESENT 28794 logs 1 scratch PRESENT;
hangsynth113 audit ABSENT logs 0 scratch PRESENT;
health150 audit ABSENT logs 16 scratch PRESENT;
assets148 audit ABSENT logs 3 scratch PRESENT;
phoneready25 audit PRESENT 9735 logs 7 scratch ABSENT;
push214 audit PRESENT 4505 logs 4 scratch ABSENT;
push215 audit ABSENT logs 0 scratch PRESENT;
tmpimage153 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status124 phase-release126 phase-hangsynth113 phase-health150 phase-assets148 phase-phoneready25 phase-push214 phase-push215 phase-tmpimage153.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
6 of 7 briefed slots excl. own (status124 present 58675 B, release126 present 4370 B, hangsynth113 present 46291 B, health150 present 0 B, assets148 present 3506 B, push215 present 3302 B; phoneready25 no dir at snapshot; push214-or-215 slot present as push215, push214 no dir at snapshot).
Own `phase-tmpimage153` excluded from counts.
Churn TMPIMAGE152 probe (06:52:43) -> this probe scan (06:54:06):
`phase-assets148`, `phase-hangsynth113`, `phase-health150`, `phase-push215`, `phase-release126` dirs new at census snapshot vs TMPIMAGE152 census;
`phase-push214`, `phase-shafix76` gone vs TMPIMAGE152 census scan;
`phase-status124` present in both, grew 6006 -> 58675 B;
guard trio + ipa + muperfect unchanged;
ASSETS148 audit ABSENT at probe (logs 3, scratch PRESENT) and at endprobe (logs 3, scratch PRESENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:54:06 -> 06:54:07: none (31 -> 31 excl. own, listdir only, no new/gone);
sibling snapshots unchanged at probe vs endprobe (audit/logs/scratch identical for status124/release126/hangsynth113/health150/assets148/phoneready25/push214/push215).

Disk watch: census-live DF_FREE_LIVE 7908319232 at probe
(census log). TMPIMAGE152 probe token 7922634752, TMPIMAGE151 probe token 7930617856, TMPIMAGE150 probe token 7932739584, TMPIMAGE149 probe token 7938396160, TMPIMAGE148 probe token 7947882496, TMPIMAGE147 probe token 7954300928, TMPIMAGE146 probe token 7961772032, TMPIMAGE145 probe token 7967043584, TMPIMAGE144 probe token 7968624640, TMPIMAGE143 probe token 7971840000, TMPIMAGE142 probe token 7979261952, TMPIMAGE141 probe token 7990595584, TMPIMAGE140 probe token 7992934400 carried here in arithmetic.
Arithmetic: 7908319232-7922634752=-14315520
Arithmetic: 7908319232-7930617856=-22298624
Arithmetic: 7908319232-7932739584=-24420352
Arithmetic: 7908319232-7938396160=-30076928
Arithmetic: 7908319232-7947882496=-39563264
Arithmetic: 7908319232-7954300928=-45981696
Arithmetic: 7908319232-7961772032=-53452800
Arithmetic: 7908319232-7967043584=-58724352
Arithmetic: 7908319232-7968624640=-60305408
Arithmetic: 7908319232-7971840000=-63520768
Arithmetic: 7908319232-7979261952=-70942720
Arithmetic: 7908319232-7990595584=-82276352
Arithmetic: 7908319232-7992934400=-84615168
Live free vs TMPIMAGE152 probe by -14315520 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7908319232 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 9
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7731284
- NONZERO_TOTAL_BYTES_DU 1366878308
- ALL_PHASE_DU_TOTAL 1367201139
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7908319232

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-152 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage153` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status124/release126/hangsynth113/health150/assets148/phoneready25/push214-or-215 + own — status124/release126/hangsynth113/health150/assets148/push215 present scratch, push214-or-215 slot present as push215);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-status124 briefed ACTIVE and present; phase-release126 briefed ACTIVE and present; phase-hangsynth113 briefed ACTIVE and present; phase-health150 briefed ACTIVE and present; phase-assets148 briefed ACTIVE and present; phase-phoneready25 briefed ACTIVE but no dir at snapshot; phase-push215 briefed ACTIVE (push214-or-215 slot) and present; phase-push214 briefed ACTIVE (push214-or-215 slot) but no dir at snapshot).

## Delta vs TMPIMAGE152

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE152:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE152 census scan: `phase-push214`, `phase-shafix76`.
New at census snapshot scan: `phase-assets148`, `phase-hangsynth113`, `phase-health150`, `phase-push215`, `phase-release126`.
Changed: `phase-status124` 6006 -> 58675 (+52669).
Phase dirs excl. own 28 -> 31 (+3; +5 new -2 gone = +3; scan snapshot 31, endprobe 31).
Depth≤2 nonzero total 7644037 -> 7731284 (+87247; gone nonzero -22891 (phase-push214),
new nonzero +57469 (phase-assets148 3506, phase-hangsynth113 46291, phase-push215 3302, phase-release126 4370, plus zero health150),
status124 delta +52669,
guard/ipa/muperfect delta 0,
net +87247).
Arithmetic: 7731284-7644037=87247
Arithmetic: 1366878308-1366791061=87247
Arithmetic: 1367201139-1367113892=87247
Arithmetic: 31-28=3
Arithmetic: 9-6=3
Arithmetic: 22-22=0
Arithmetic: 58675-6006=52669
Arithmetic: 3506+46291+3302+4370=57469
Arithmetic: 7644037+57469=7701506
Arithmetic: 7701506-22891=7678615
Arithmetic: 7678615+52669=7731284
Arithmetic: 3506+46291+11997+1668659+117808+5816676+3302+4370+58675=7731284
Arithmetic: 3506+46291+430722241+929689528+117808+6232587+3302+4370+58675=1366878308
Arithmetic: 1366878308+322831=1367201139
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+3302=1366765466
Arithmetic: 1366765466+4370=1366769836
Arithmetic: 1366769836+58675=1366828511
Arithmetic: 1366828511+3506=1366832017
Arithmetic: 1366832017+46291=1366878308
DU nonzero total 1366791061 -> 1366878308 (+87247). All-phase du
total 1367113892 -> 1367201139 (+87247). Zero count 22 -> 22
(depth≤2; gone zero shafix76, gone nonzero push214, new zero health150, new nonzero assets148/hangsynth113/push215/release126, status124 already nonzero).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS148 audit ABSENT at probe and endprobe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:54:06. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.633h) |
| tmp/phase-assets148 | 3506 | 3506 | 1 | 2026-12-12T06:53:53+02:00 | 2026-12-12T06:53:53+02:00 | ACTIVE briefed (<24h, 0.004h; new) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.003h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.250h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.939h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.046h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.542h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.908h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.908h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.907h) |
| tmp/phase-hangsynth113 | 46291 | 46291 | 1 | 2026-12-12T06:53:27+02:00 | 2026-12-12T06:53:27+02:00 | ACTIVE briefed (<24h, 0.011h; new) |
| tmp/phase-health150 | 0 | 0 | 0 | 2026-12-12T06:53:51+02:00 | 2026-12-12T06:53:51+02:00 | ZERO (ACTIVE briefed <24h, 0.004h; new) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.907h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.189h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.901h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.902h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 7.901h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.546h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.554h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.452h) |
| tmp/phase-push215 | 3302 | 3302 | 1 | 2026-12-12T06:54:02+02:00 | 2026-12-12T06:54:02+02:00 | ACTIVE briefed (<24h, 0.001h; new; push214-or-215 slot) |
| tmp/phase-release126 | 4370 | 4370 | 1 | 2026-12-12T06:53:22+02:00 | 2026-12-12T06:53:22+02:00 | ACTIVE briefed (<24h, 0.012h; new) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.853h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.853h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.852h) |
| tmp/phase-status124 | 58675 | 58675 | 2 | 2026-12-12T06:52:54+02:00 | 2026-12-12T06:53:22+02:00 | ACTIVE briefed (<24h, 0.012h; grew 6006->58675) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.852h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.065h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.452h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.552h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.862h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-phoneready25 no dir at snapshot scan; tmp/phase-push214 no dir at snapshot scan (push214-or-215 slot present as tmp/phase-push215).
Endprobe churn: none 31 -> 31 excl. own (listdir only); sibling snapshots identical probe vs endprobe.
ASSETS148 sibling audit ABSENT at probe and at endprobe (logs 3, scratch PRESENT at both); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 9,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
6 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7731284 B; nonzero `du -sb` total
1366878308 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367201139 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.811h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.189h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.954h old); touch newest 2026-12-11T19:50:13+02:00 (11.065h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:54:06+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE152/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T06:54:06+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE152 tokens
(untouched vs TMPIMAGE152); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.542 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.046 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.546 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:54:06+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.542h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 15.046h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.546h remaining). Live depth≤2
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
status124/release126/hangsynth113/health150/assets148/phoneready25/push214/push215/tmpimage153 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE152 hours 13.565/15.069/13.569 at
its probe, TMPIMAGE151 hours 13.590/15.094/13.594, TMPIMAGE150 hours 13.616/15.120/13.620, TMPIMAGE149 hours 13.636/15.140/13.640, TMPIMAGE148 hours 13.663/15.167/13.667, TMPIMAGE147 hours 13.691/15.196/13.695, TMPIMAGE146 hours 13.714/15.218/13.718, TMPIMAGE145 hours 13.739/15.243/13.742, TMPIMAGE144 hours 13.761/15.266/13.765, TMPIMAGE143 hours 13.784/15.289/13.788, TMPIMAGE142 hours 13.812/15.316/13.816 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage153.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 9,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7731284,
NONZERO_TOTAL_BYTES_DU 1366878308, ALL_PHASE_DU_TOTAL 1367201139,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.542/15.046/13.546,
prior 13.565/15.069/13.569,
prior 13.590/15.094/13.594,
prior 13.616/15.120/13.620,
prior 13.636/15.140/13.640,
prior 13.663/15.167/13.667,
prior 13.691/15.196/13.695,
prior 13.714/15.218/13.718,
prior 13.739/15.243/13.742,
prior 13.761/15.266/13.765,
prior 13.784/15.289/13.788,
prior 13.812/15.316/13.816,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status124
tmp/phase-release126 tmp/phase-hangsynth113
tmp/phase-health150 tmp/phase-assets148
tmp/phase-phoneready25 tmp/phase-push214 tmp/phase-push215
tmp/phase-tmpimage153
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-push212,
tmp/stockxbl/xbl.elf,
delta arithmetic 7731284-7644037=87247,
1366878308-1366791061=87247, 1367201139-1367113892=87247,
31-28=3, 9-6=3, 22-22=0,
7908319232, 7922634752, 7930617856, 7932739584, 7938396160, 7947882496, 7954300928, 7961772032, 7967043584, 7968624640, 7971840000, 7979261952, 7990595584, 7992934400,
87247, 52669, 57469, -14315520, -22298624, -24420352, -30076928, -39563264, -45981696, -53452800, -58724352, -60305408, -63520768, -70942720, -82276352, -84615168, 11.811, 11.189, 11.065, 8.954,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage153-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage153/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage153-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage153-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage153-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage153-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage153.py`,
`logs/phase-tmpimage153-*.log`.
