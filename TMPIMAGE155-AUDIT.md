# TMPIMAGE155 audit — `tmp/phase-*` census #155 (REPORT ONLY)

Lane TMPIMAGE155. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage155/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage155-*.log`.
Harness: `scripts/test-tmpimage155.py`.

Sources read: `TMPIMAGE154-AUDIT.md` (30 dirs excl. own, 6 nonzero
7630007 B depth≤2 / 1366777031 B du, 24 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 13.511h /
drivers2 15.015h / pack10 13.515h remaining then at
2026-12-12T06:55:57+02:00, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS149-AUDIT.md` sibling
snapshot-or-absent (ABSENT at probe and at endprobe this lane,
logs 3, scratch PRESENT; see below).
Primary evidence: `logs/phase-tmpimage155-census.log` (probe
2026-12-12T06:57:12+02:00, cutoff 2026-12-11T06:57:12+02:00;
end listdir re-check in same log 2026-12-12T06:57:13+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status125 audit PRESENT 60089 logs 2 scratch PRESENT;
release128 audit PRESENT 29160 logs 1 scratch PRESENT;
hangsynth114 audit ABSENT logs 3 scratch ABSENT;
health152 audit ABSENT logs 16 scratch PRESENT;
assets149 audit ABSENT logs 3 scratch PRESENT;
devsess26 audit ABSENT logs 0 scratch PRESENT;
push216 audit ABSENT logs 0 scratch PRESENT;
tmpimage155 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status125 phase-release128 phase-hangsynth114 phase-health152 phase-assets149 phase-devsess26 phase-push216 phase-tmpimage155.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
6 of 7 briefed slots excl. own (status125 present 7196 B, release128 present 0 B, health152 present 0 B, assets149 present 30240 B, devsess26 present 0 B, push216 present 0 B; hangsynth114 no dir at snapshot).
Own `phase-tmpimage155` excluded from counts.
Churn TMPIMAGE154 probe (06:55:57) -> this probe scan (06:57:12):
`phase-assets149`, `phase-devsess26`, `phase-health152`, `phase-push216`, `phase-release128` dirs new at census snapshot vs TMPIMAGE154 census;
`phase-hangsynth114`, `phase-health151`, `phase-pitgate23`, `phase-push215` gone vs TMPIMAGE154 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS149 audit ABSENT at probe (logs 3, scratch PRESENT) and at endprobe (logs 3, scratch PRESENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:57:12 -> 06:57:13: none (31 -> 31 excl. own, listdir only, no new/gone);
sibling snapshots unchanged at probe vs endprobe (audit/logs/scratch identical for status125/release128/hangsynth114/health152/assets149/devsess26/push216/tmpimage155).

Disk watch: census-live DF_FREE_LIVE 7908208640 at probe
(census log). TMPIMAGE154 probe token 7909314560, TMPIMAGE153 probe token 7908319232, TMPIMAGE152 probe token 7922634752, TMPIMAGE151 probe token 7930617856, TMPIMAGE150 probe token 7932739584, TMPIMAGE149 probe token 7938396160, TMPIMAGE148 probe token 7947882496, TMPIMAGE147 probe token 7954300928, TMPIMAGE146 probe token 7961772032, TMPIMAGE145 probe token 7967043584, TMPIMAGE144 probe token 7968624640, TMPIMAGE143 probe token 7971840000, TMPIMAGE142 probe token 7979261952, TMPIMAGE141 probe token 7990595584, TMPIMAGE140 probe token 7992934400 carried here in arithmetic.
Arithmetic: 7908208640-7909314560=-1105920
Arithmetic: 7908208640-7908319232=-110592
Arithmetic: 7908208640-7922634752=-14426112
Arithmetic: 7908208640-7930617856=-22409216
Arithmetic: 7908208640-7932739584=-24530944
Arithmetic: 7908208640-7938396160=-30187520
Arithmetic: 7908208640-7947882496=-39673856
Arithmetic: 7908208640-7954300928=-46092288
Arithmetic: 7908208640-7961772032=-53563392
Arithmetic: 7908208640-7967043584=-58834944
Arithmetic: 7908208640-7968624640=-60416000
Arithmetic: 7908208640-7971840000=-63631360
Arithmetic: 7908208640-7979261952=-71053312
Arithmetic: 7908208640-7990595584=-82386944
Arithmetic: 7908208640-7992934400=-84725760
Live free vs TMPIMAGE154 probe by -1105920 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7908208640 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7652576
- NONZERO_TOTAL_BYTES_DU 1366799600
- ALL_PHASE_DU_TOTAL 1367122431
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7908208640

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-154 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage155` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status125/release128/hangsynth114/health152/assets149/devsess26/push216 + own — status125/release128/health152/assets149/devsess26/push216 present scratch, hangsynth114 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-status125 briefed ACTIVE and present; phase-release128 briefed ACTIVE and present; phase-hangsynth114 briefed ACTIVE but no dir at snapshot; phase-health152 briefed ACTIVE and present; phase-assets149 briefed ACTIVE and present; phase-devsess26 briefed ACTIVE and present; phase-push216 briefed ACTIVE and present).

## Delta vs TMPIMAGE154

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE154:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE154 census scan: `phase-hangsynth114`, `phase-health151`, `phase-pitgate23`, `phase-push215`.
New at census snapshot scan: `phase-assets149`, `phase-devsess26`, `phase-health152`, `phase-push216`, `phase-release128`.
Changed: none among continuing nonzero dirs (status125 7196 unchanged, guard/ipa/muperfect unchanged).
Phase dirs excl. own 30 -> 31 (+1; +5 new -4 gone = +1; scan snapshot 31, endprobe 31).
Depth≤2 nonzero total 7630007 -> 7652576 (+22569; gone nonzero -7671 (phase-push215 7671),
new nonzero +30240 (phase-assets149 30240, plus zero devsess26/health152/push216/release128),
guard/ipa/muperfect/status125 delta 0,
net +22569).
Arithmetic: 7652576-7630007=22569
Arithmetic: 1366799600-1366777031=22569
Arithmetic: 1367122431-1367099862=22569
Arithmetic: 31-30=1
Arithmetic: 6-6=0
Arithmetic: 25-24=1
Arithmetic: 30240-7671=22569
Arithmetic: 7630007-7671=7622336
Arithmetic: 7622336+30240=7652576
Arithmetic: 30240+11997+1668659+117808+5816676+7196=7652576
Arithmetic: 30240+430722241+929689528+117808+6232587+7196=1366799600
Arithmetic: 1366799600+322831=1367122431
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+30240=1366792404
Arithmetic: 1366792404+7196=1366799600
DU nonzero total 1366777031 -> 1366799600 (+22569). All-phase du
total 1367099862 -> 1367122431 (+22569). Zero count 24 -> 25
(depth≤2; gone zero hangsynth114/health151/pitgate23, gone nonzero push215, new zero devsess26/health152/push216/release128, new nonzero assets149).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS149 audit ABSENT at probe and endprobe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:57:12. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.685h) |
| tmp/phase-assets149 | 30240 | 30240 | 2 | 2026-12-12T06:57:12+02:00 | 2026-12-12T06:57:12+02:00 | ACTIVE briefed (<24h, 0.000h; new) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.054h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.302h) |
| tmp/phase-devsess26 | 0 | 0 | 0 | 2026-12-12T06:57:09+02:00 | 2026-12-12T06:57:09+02:00 | ZERO (ACTIVE briefed <24h, 0.001h; new) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.990h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.994h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.490h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.960h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.960h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.959h) |
| tmp/phase-health152 | 0 | 0 | 0 | 2026-12-12T06:57:01+02:00 | 2026-12-12T06:57:01+02:00 | ZERO (ACTIVE briefed <24h, 0.003h; new) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.959h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.241h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.953h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.954h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 7.953h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.494h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.606h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.504h) |
| tmp/phase-push216 | 0 | 0 | 0 | 2026-12-12T06:56:40+02:00 | 2026-12-12T06:56:40+02:00 | ZERO (ACTIVE briefed <24h, 0.009h; new) |
| tmp/phase-release128 | 0 | 0 | 0 | 2026-12-12T06:56:31+02:00 | 2026-12-12T06:56:31+02:00 | ZERO (ACTIVE briefed <24h, 0.011h; new) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.905h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.905h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.904h) |
| tmp/phase-status125 | 7196 | 7196 | 1 | 2026-12-12T06:54:59+02:00 | 2026-12-12T06:54:59+02:00 | ACTIVE briefed (<24h, 0.037h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.904h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.117h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.504h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.604h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.914h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth114 no dir at snapshot scan.
Endprobe churn: none 31 -> 31 excl. own (listdir only); sibling snapshots identical probe vs endprobe.
ASSETS149 sibling audit ABSENT at probe and at endprobe (logs 3, scratch PRESENT at both); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
6 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7652576 B; nonzero `du -sb` total
1366799600 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367122431 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.863h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.241h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.006h old); touch newest 2026-12-11T19:50:13+02:00 (11.117h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:57:12+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE154/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T06:57:12+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE154 tokens
(untouched vs TMPIMAGE154); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.490 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.994 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.494 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:57:12+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.490h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.994h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.494h remaining). Live depth≤2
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
status125/release128/hangsynth114/health152/assets149/devsess26/push216/tmpimage155 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE154 hours 13.511/15.015/13.515 at
its probe, TMPIMAGE153 hours 13.542/15.046/13.546, TMPIMAGE152 hours 13.565/15.069/13.569, TMPIMAGE151 hours 13.590/15.094/13.594, TMPIMAGE150 hours 13.616/15.120/13.620, TMPIMAGE149 hours 13.636/15.140/13.640, TMPIMAGE148 hours 13.663/15.167/13.667, TMPIMAGE147 hours 13.691/15.196/13.695, TMPIMAGE146 hours 13.714/15.218/13.718, TMPIMAGE145 hours 13.739/15.243/13.742, TMPIMAGE144 hours 13.761/15.266/13.765, TMPIMAGE143 hours 13.784/15.289/13.788, TMPIMAGE142 hours 13.812/15.316/13.816 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage155.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7652576,
NONZERO_TOTAL_BYTES_DU 1366799600, ALL_PHASE_DU_TOTAL 1367122431,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.490/14.994/13.494,
prior 13.511/15.015/13.515,
prior 13.542/15.046/13.546,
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
ACTIVE dirname tokens tmp/phase-status125
tmp/phase-release128 tmp/phase-hangsynth114
tmp/phase-health152 tmp/phase-assets149
tmp/phase-devsess26 tmp/phase-push216
tmp/phase-tmpimage155
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-push215,
tmp/stockxbl/xbl.elf,
delta arithmetic 7652576-7630007=22569,
1366799600-1366777031=22569, 1367122431-1367099862=22569,
31-30=1, 6-6=0, 25-24=1,
7908208640, 7909314560, 7908319232, 7922634752, 7930617856, 7932739584, 7938396160, 7947882496, 7954300928, 7961772032, 7967043584, 7968624640, 7971840000, 7979261952, 7990595584, 7992934400,
22569, 30240, -1105920, -110592, -14426112, -22409216, -24530944, -30187520, -39673856, -46092288, -53563392, -58834944, -60416000, -63631360, -71053312, -82386944, -84725760, 11.863, 11.241, 11.117, 9.006,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage155-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage155/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage155-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage155-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage155-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage155-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage155.py`,
`logs/phase-tmpimage155-*.log`.
