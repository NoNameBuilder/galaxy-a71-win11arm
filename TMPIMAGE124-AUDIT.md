# TMPIMAGE124 audit — `tmp/phase-*` census #124 (REPORT ONLY)

Lane TMPIMAGE124. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage124/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage124-*.log`.
Harness: `scripts/test-tmpimage124.py`.

Sources read: `TMPIMAGE123-AUDIT.md` (29 dirs excl. own, 7 nonzero
7635504 B depth≤2 / 1366782528 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.405h /
drivers2 15.909h / pack10 14.409h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS120-AUDIT.md` sibling
snapshot-or-absent (PRESENT 34031 B at census probe this lane,
logs 8 at probe, scratch ABSENT at probe scan; see below).
Primary evidence: `logs/phase-tmpimage124-census.log` (probe
2026-12-12T06:04:07+02:00, cutoff 2026-12-11T06:04:07+02:00;
end listdir re-check in same log 2026-12-12T06:04:07+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status104 audit PRESENT 50187 logs 1 scratch PRESENT;
release102 audit PRESENT 28274 logs 0 scratch ABSENT;
hangsynth95 audit ABSENT logs 6 scratch ABSENT;
health131 audit PRESENT 22379 logs 17 scratch ABSENT;
assets120 audit PRESENT 34031 logs 8 scratch ABSENT;
phoneready20 audit PRESENT 10055 logs 6 scratch ABSENT;
push194 audit PRESENT 4331 logs 3 scratch ABSENT;
tmpimage124 audit ABSENT logs 1 scratch PRESENT (own).
ACTIVE_NAMES phase-status104 phase-release102 phase-hangsynth95 phase-health131 phase-assets120 phase-phoneready20 phase-push194 phase-tmpimage124.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
1 of 7 briefed excl. own (status104 present 0 B;
release102 no dir at snapshot;
hangsynth95 no dir at snapshot;
health131 no dir at snapshot;
assets120 no dir at snapshot;
phoneready20 no dir at snapshot;
push194 no dir at snapshot).
Own `phase-tmpimage124` excluded from counts.
Churn TMPIMAGE123 probe (06:02:20) -> this probe scan (06:04:07):
`phase-push195` 0 B, `phase-stockready19` 0 B dirs new vs TMPIMAGE123 census;
`phase-assets120` 2643 B, `phase-health131` 1387 B, `phase-push194` 16334 B gone vs TMPIMAGE123 census;
guard trio + ipa + muperfect unchanged;
ASSETS120 audit PRESENT 34031 at probe (logs 8 at probe, scratch ABSENT at scan; sibling snapshot-or-absent, may churn after).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:04:07 -> 06:04:07: no dir new/gone (28 -> 28 excl. own, listdir only);
sibling snapshots unchanged at endprobe (census log ENDSIBLING lines).

Disk watch: census-live DF_FREE_LIVE 8093765632 at probe
(census log). TMPIMAGE123 probe token 8096612352, TMPIMAGE122 probe token 8106909696, TMPIMAGE121 probe token 8102637568, TMPIMAGE120 probe token 8110161920, ASSETS118 start token 8110493696, ASSETS118 end token 8109654016, TMPIMAGE119 probe token 8118411264, ASSETS117 start token 8114003968, ASSETS117 end token 8113778688, ASSETS120 start token 8099696640, ASSETS120 end token 8097738752 carried here in arithmetic.
Arithmetic: 8093765632-8096612352=-2846720
Arithmetic: 8093765632-8106909696=-13144064
Arithmetic: 8093765632-8102637568=-8871936
Arithmetic: 8093765632-8110161920=-16396288
Arithmetic: 8093765632-8110493696=-16728064
Arithmetic: 8093765632-8109654016=-15888384
8093765632-8118411264=-24645632
8093765632-8114003968=-20238336
8093765632-8113778688=-20013056
8093765632-8099696640=-5931008
8093765632-8097738752=-3973120
Live free below TMPIMAGE123 probe by 2846720 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8093765632 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7615140
- NONZERO_TOTAL_BYTES_DU 1366762164
- ALL_PHASE_DU_TOTAL 1367084995
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8093765632

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-123 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts (this probe: phase-flash-pit.txt, phase-mcfgint-validate.txt, phase-push42-tree.txt). Own scratch `phase-tmpimage124` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status104/release102/hangsynth95/health131/assets120/phoneready20/push194 + own — present as dir at snapshot: 1 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-push195, phase-stockready19, not briefed ACTIVE this lane; phase-status104 briefed ACTIVE and present; phase-release102/hangsynth95/health131/assets120/phoneready20/push194 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE123

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE123:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE123 census snapshot: `phase-assets120` 2643, `phase-health131` 1387, `phase-push194` 16334.
New at census snapshot scan: `phase-push195` 0, `phase-stockready19` 0.
Changed: none among retained dirs (guard trio + ipa + muperfect unchanged; retained zero dirs mtimes unchanged except new push195/stockready19).
Phase dirs excl. own 29 -> 28 (-1; +2 new -3 gone = -1; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7635504 -> 7615140 (-20364; gone nonzero -20364,
new nonzero +0, changed 0,
net -20364).
Arithmetic: 7615140-7635504=-20364
Arithmetic: 1366762164-1366782528=-20364
Arithmetic: 1367084995-1367105359=-20364
Arithmetic: 28-29=-1
Arithmetic: 4-7=-3
Arithmetic: 24-22=2
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 2643+1387+16334=20364
Arithmetic: 0+0=0
Arithmetic: 22379-22140=239
DU nonzero total 1366782528 -> 1366762164 (-20364). All-phase du
total 1367105359 -> 1367084995 (-20364). Zero count 22 -> 24
(depth≤2; new zero push195+stockready19, gone zero none, gone nonzero assets120/health131/push194; status104 zero retained).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:04:07. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.879h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.375h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.356h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.379h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push195 | 0 | 0 | 0 | 2026-12-12T06:03:46+02:00 | 2026-12-12T06:03:46+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status104 | 0 | 0 | 0 | 2026-12-12T06:02:09+02:00 | 2026-12-12T06:02:09+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-stockready19 | 0 | 0 | 0 | 2026-12-12T06:04:05+02:00 | 2026-12-12T06:04:05+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release102, tmp/phase-hangsynth95, tmp/phase-health131, tmp/phase-assets120, tmp/phase-phoneready20, tmp/phase-push194 no dir at snapshot scan.
Endprobe churn: no dir new/gone 28 -> 28 excl. own (listdir only); sibling snapshots unchanged.
ASSETS120 sibling audit PRESENT 34031 at probe (logs 8 at probe / 8 at endprobe, scratch ABSENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
1 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7615140 B; nonzero `du -sb` total
1366762164 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367084995 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (10.978h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.356h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.121h old); touch newest 2026-12-11T19:50:13+02:00 (10.232h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:04:07+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE123/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 06:04:07 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE123 tokens
(untouched vs TMPIMAGE123); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.375 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.879 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.379 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:04:07+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.375h), before
2026-12-12T21:56:52+02:00 (drivers2, 15.879h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.379h). Live depth≤2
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
status104/release102/hangsynth95/health131/assets120/phoneready20/push194/tmpimage124 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE123 hours 14.405/15.909/14.409 at
its probe, TMPIMAGE122 hours 14.424/15.928/14.428 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage124.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7615140,
NONZERO_TOTAL_BYTES_DU 1366762164, ALL_PHASE_DU_TOTAL 1367084995,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.375/15.879/14.379,
prior 14.405/15.909/14.409,
prior 14.424/15.928/14.428,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status104
tmp/phase-release102 tmp/phase-hangsynth95
tmp/phase-health131 tmp/phase-assets120
tmp/phase-phoneready20 tmp/phase-push194
tmp/phase-tmpimage124 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/stockxbl/xbl.elf,
delta arithmetic 7615140-7635504=-20364,
1366762164-1366782528=-20364, 1367084995-1367105359=-20364,
28-29=-1, 4-7=-3, 24-22=2,
8093765632, 8096612352, 8106909696, 8102637568, 8110161920, 8110493696, 8109654016, 8118411264, 8114003968, 8113778688, 8099696640, 8097738752,
50187, 28274, 22379, 34031, 10055, 4331, 2643, 1387, 16334, 20364, 239, -2846720, -13144064, -8871936, -16396288, -16728064, -15888384, -24645632, -20238336, -20013056, -5931008, -3973120, 10.356, 10.232, 8.121, 10.978,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage124-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage124/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage124-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage124-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage124-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage124-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage124.py`,
`logs/phase-tmpimage124-*.log`.
