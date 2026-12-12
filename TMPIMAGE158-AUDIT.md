# TMPIMAGE158 audit — `tmp/phase-*` census #158 (REPORT ONLY)

Lane TMPIMAGE158. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage158/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage158-*.log`.
Harness: `scripts/test-tmpimage158.py`.

Sources read: `TMPIMAGE157-AUDIT.md` (28 dirs excl. own, 5 nonzero
7618257 B depth≤2 / 1366765281 B du, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 13.434h /
drivers2 14.938h / pack10 13.438h remaining then at
2026-12-12T07:00:34+02:00, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS152-AUDIT.md` sibling
snapshot-or-absent (ABSENT at probe and at endprobe this lane,
logs 3, scratch PRESENT; see below).
Primary evidence: `logs/phase-tmpimage158-census.log` (probe
2026-12-12T07:02:04+02:00, cutoff 2026-12-11T07:02:04+02:00;
end listdir re-check in same log 2026-12-12T07:02:05+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status127 audit ABSENT logs 1 scratch PRESENT;
release131 audit PRESENT 30343 logs 0 scratch ABSENT;
hangsynth116 audit ABSENT logs 1 scratch PRESENT;
health154 audit PRESENT 17358 logs 20 scratch ABSENT;
assets152 audit ABSENT logs 3 scratch PRESENT;
stockready29 audit PRESENT 9475 logs 1 scratch ABSENT;
push217 audit ABSENT logs 0 scratch PRESENT;
tmpimage158 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status127 phase-release131 phase-hangsynth116 phase-health154 phase-assets152 phase-stockready29 phase-push217 phase-tmpimage158.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed slots excl. own (status127 present 6237 B, hangsynth116 present 0 B, assets152 present 3439 B, push217 present 1711 B; release131/health154/stockready29 no dir at snapshot).
Own `phase-tmpimage158` excluded from counts.
Churn TMPIMAGE157 probe (07:00:34) -> this probe scan (07:02:04):
`phase-assets152`, `phase-hangsynth116`, `phase-push217`, `phase-status127` dirs new at census snapshot vs TMPIMAGE157 census;
`phase-assets151`, `phase-phoneready26`, `phase-release130` gone vs TMPIMAGE157 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS152 audit ABSENT at probe (logs 3, scratch PRESENT) and at endprobe (logs 3, scratch PRESENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:02:04 -> 07:02:05: dir list none (29 -> 29 excl. own, listdir only, no new/gone);
sibling snapshots unchanged at probe vs endprobe except release131 logs 0 -> 4 (audit/size/scratch identical for all; audit/logs/scratch otherwise identical for status127/release131/hangsynth116/health154/assets152/stockready29/push217/tmpimage158).

Disk watch: census-live DF_FREE_LIVE 7891591168 at probe
(census log). TMPIMAGE157 probe token 7893991424, TMPIMAGE156 probe token 7903961088, TMPIMAGE155 probe token 7908208640, TMPIMAGE154 probe token 7909314560, TMPIMAGE153 probe token 7908319232, TMPIMAGE152 probe token 7922634752, TMPIMAGE151 probe token 7930617856, TMPIMAGE150 probe token 7932739584, TMPIMAGE149 probe token 7938396160, TMPIMAGE148 probe token 7947882496, TMPIMAGE147 probe token 7954300928, TMPIMAGE146 probe token 7961772032, TMPIMAGE145 probe token 7967043584, TMPIMAGE144 probe token 7968624640, TMPIMAGE143 probe token 7971840000, TMPIMAGE142 probe token 7979261952, TMPIMAGE141 probe token 7990595584, TMPIMAGE140 probe token 7992934400 carried here in arithmetic.
Arithmetic: 7891591168-7893991424=-2400256
Arithmetic: 7891591168-7903961088=-12369920
Arithmetic: 7891591168-7908208640=-16617472
Arithmetic: 7891591168-7909314560=-17723392
Arithmetic: 7891591168-7908319232=-16728064
Arithmetic: 7891591168-7922634752=-31043584
Arithmetic: 7891591168-7930617856=-39026688
Arithmetic: 7891591168-7932739584=-41148416
Arithmetic: 7891591168-7938396160=-46804992
Arithmetic: 7891591168-7947882496=-56291328
Arithmetic: 7891591168-7954300928=-62709760
Arithmetic: 7891591168-7961772032=-70180864
Arithmetic: 7891591168-7967043584=-75452416
Arithmetic: 7891591168-7968624640=-77033472
Arithmetic: 7891591168-7971840000=-80248832
Arithmetic: 7891591168-7979261952=-87670784
Arithmetic: 7891591168-7990595584=-99004416
Arithmetic: 7891591168-7992934400=-101343232
Live free vs TMPIMAGE157 probe by -2400256 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7891591168 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7626527
- NONZERO_TOTAL_BYTES_DU 1366773551
- ALL_PHASE_DU_TOTAL 1367096382
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7891591168

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-157 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage158` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status127/release131/hangsynth116/health154/assets152/stockready29/push217 + own — status127/hangsynth116/assets152/push217 present scratch, release131/health154/stockready29 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-status127 briefed ACTIVE and present; phase-release131 briefed ACTIVE but no dir at snapshot; phase-hangsynth116 briefed ACTIVE and present; phase-health154 briefed ACTIVE but no dir at snapshot; phase-assets152 briefed ACTIVE and present; phase-stockready29 briefed ACTIVE but no dir at snapshot; phase-push217 briefed ACTIVE and present).

## Delta vs TMPIMAGE157

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE157:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE157 census scan: `phase-assets151`, `phase-phoneready26`, `phase-release130`.
New at census snapshot scan: `phase-assets152`, `phase-hangsynth116`, `phase-push217`, `phase-status127`.
Changed: none among continuing nonzero dirs (guard/ipa/muperfect unchanged).
Phase dirs excl. own 28 -> 29 (+1; +4 new -3 gone = +1; scan snapshot 29, endprobe 29).
Depth≤2 nonzero total 7618257 -> 7626527 (+8270; gone nonzero -3117 (phase-assets151 3117),
new nonzero +11387 (phase-assets152 3439 + phase-push217 1711 + phase-status127 6237, plus zero hangsynth116),
guard/ipa/muperfect delta 0,
net +8270).
Arithmetic: 7626527-7618257=8270
Arithmetic: 1366773551-1366765281=8270
Arithmetic: 1367096382-1367088112=8270
Arithmetic: 29-28=1
Arithmetic: 7-5=2
Arithmetic: 22-23=-1
Arithmetic: 3439+1711+6237=11387
Arithmetic: 11387-3117=8270
Arithmetic: 7618257-3117=7615140
Arithmetic: 7615140+11387=7626527
Arithmetic: 3439+11997+1668659+117808+5816676+1711+6237=7626527
Arithmetic: 3439+430722241+929689528+117808+6232587+1711+6237=1366773551
Arithmetic: 1366773551+322831=1367096382
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+3439+1711+6237=1366773551
DU nonzero total 1366765281 -> 1366773551 (+8270). All-phase du
total 1367088112 -> 1367096382 (+8270). Zero count 23 -> 22
(depth≤2; gone zero phoneready26/release130, gone nonzero assets151, new zero hangsynth116, new nonzero assets152/push217/status127).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS152 audit ABSENT at probe and endprobe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:02:04. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.766h) |
| tmp/phase-assets152 | 3439 | 3439 | 1 | 2026-12-12T07:01:39+02:00 | 2026-12-12T07:01:39+02:00 | ACTIVE briefed (<24h, 0.007h; new) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.135h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.383h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.071h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.913h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.409h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.041h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.041h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.040h) |
| tmp/phase-hangsynth116 | 0 | 0 | 0 | 2026-12-12T07:01:06+02:00 | 2026-12-12T07:01:06+02:00 | ZERO (ACTIVE briefed <24h, 0.016h; new) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.040h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.322h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.034h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.035h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.034h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.413h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.687h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.585h) |
| tmp/phase-push217 | 1711 | 1711 | 1 | 2026-12-12T07:00:55+02:00 | 2026-12-12T07:00:55+02:00 | ACTIVE briefed (<24h, 0.019h; new) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.986h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.986h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.985h) |
| tmp/phase-status127 | 6237 | 6237 | 1 | 2026-12-12T07:00:57+02:00 | 2026-12-12T07:01:02+02:00 | ACTIVE briefed (<24h, 0.017h; new) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.985h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.198h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.585h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.685h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.995h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release131 tmp/phase-health154 tmp/phase-stockready29 no dir at snapshot scan.
Endprobe churn: none 29 -> 29 excl. own (listdir only); sibling snapshots identical probe vs endprobe except release131 logs 0 -> 4.
ASSETS152 sibling audit ABSENT at probe and at endprobe (logs 3, scratch PRESENT at both); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
4 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7626527 B; nonzero `du -sb` total
1366773551 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367096382 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.944h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.322h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.087h old); touch newest 2026-12-11T19:50:13+02:00 (11.198h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:02:04+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE157/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:02:04+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE157 tokens
(untouched vs TMPIMAGE157); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.409 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.913 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.413 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:02:04+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.409h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.913h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.413h remaining). Live depth≤2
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
status127/release131/hangsynth116/health154/assets152/stockready29/push217/tmpimage158 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE157 hours 13.434/14.938/13.438 at
its probe, TMPIMAGE156 hours 13.459/14.963/13.463, TMPIMAGE155 hours 13.490/14.994/13.494, TMPIMAGE154 hours 13.511/15.015/13.515, TMPIMAGE153 hours 13.542/15.046/13.546, TMPIMAGE152 hours 13.565/15.069/13.569, TMPIMAGE151 hours 13.590/15.094/13.594, TMPIMAGE150 hours 13.616/15.120/13.620, TMPIMAGE149 hours 13.636/15.140/13.640, TMPIMAGE148 hours 13.663/15.167/13.667, TMPIMAGE147 hours 13.691/15.196/13.695, TMPIMAGE146 hours 13.714/15.218/13.718, TMPIMAGE145 hours 13.739/15.243/13.742, TMPIMAGE144 hours 13.761/15.266/13.765, TMPIMAGE143 hours 13.784/15.289/13.788, TMPIMAGE142 hours 13.812/15.316/13.816 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage158.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7626527,
NONZERO_TOTAL_BYTES_DU 1366773551, ALL_PHASE_DU_TOTAL 1367096382,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.409/14.913/13.413,
prior 13.434/14.938/13.438,
prior 13.459/14.963/13.463,
prior 13.490/14.994/13.494,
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
ACTIVE dirname tokens tmp/phase-status127
tmp/phase-release131 tmp/phase-hangsynth116
tmp/phase-health154 tmp/phase-assets152
tmp/phase-stockready29 tmp/phase-push217
tmp/phase-tmpimage158
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets151
tmp/phase-release130 tmp/phase-phoneready26,
tmp/stockxbl/xbl.elf,
delta arithmetic 7626527-7618257=8270,
1366773551-1366765281=8270, 1367096382-1367088112=8270,
29-28=1, 7-5=2, 22-23=-1,
7891591168, 7893991424, 7903961088, 7908208640, 7909314560, 7908319232, 7922634752, 7930617856, 7932739584, 7938396160, 7947882496, 7954300928, 7961772032, 7967043584, 7968624640, 7971840000, 7979261952, 7990595584, 7992934400,
8270, 11387, -2400256, -12369920, -16617472, -17723392, -16728064, -31043584, -39026688, -41148416, -46804992, -56291328, -62709760, -70180864, -75452416, -77033472, -80248832, -87670784, -99004416, -101343232, 11.944, 11.322, 11.198, 9.087,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage158-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage158/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage158-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage158-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage158-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage158-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage158.py`,
`logs/phase-tmpimage158-*.log`.
