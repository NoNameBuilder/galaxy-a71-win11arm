# TMPIMAGE154 audit — `tmp/phase-*` census #154 (REPORT ONLY)

Lane TMPIMAGE154. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage154/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage154-*.log`.
Harness: `scripts/test-tmpimage154.py`.

Sources read: `TMPIMAGE153-AUDIT.md` (31 dirs excl. own, 9 nonzero
7731284 B depth≤2 / 1366878308 B du, 22 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 13.542h /
drivers2 15.046h / pack10 13.546h remaining then at
2026-12-12T06:54:06+02:00, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS148-AUDIT.md` sibling
snapshot-or-absent (PRESENT 45513 B at probe and at endprobe this lane,
logs 8, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage154-census.log` (probe
2026-12-12T06:55:57+02:00, cutoff 2026-12-11T06:55:57+02:00;
end listdir re-check in same log 2026-12-12T06:55:57+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status125 audit ABSENT logs 1 scratch PRESENT;
release127 audit PRESENT 29125 logs 6 scratch ABSENT;
hangsynth114 audit ABSENT logs 1 scratch PRESENT;
health151 audit ABSENT logs 19 scratch PRESENT;
assets148 audit PRESENT 45513 logs 8 scratch ABSENT;
stocksess26 audit PRESENT 12145 logs 5 scratch ABSENT;
push215 audit ABSENT logs 0 scratch PRESENT;
tmpimage154 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status125 phase-release127 phase-hangsynth114 phase-health151 phase-assets148 phase-stocksess26 phase-push215 phase-tmpimage154.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed slots excl. own (status125 present 7196 B, hangsynth114 present 0 B, health151 present 0 B, push215 present 7671 B; release127 no dir at snapshot, assets148 no dir at snapshot, stocksess26 no dir at snapshot).
Own `phase-tmpimage154` excluded from counts.
Churn TMPIMAGE153 probe (06:54:06) -> this probe scan (06:55:57):
`phase-hangsynth114`, `phase-health151`, `phase-pitgate23`, `phase-status125` dirs new at census snapshot vs TMPIMAGE153 census;
`phase-assets148`, `phase-hangsynth113`, `phase-health150`, `phase-release126`, `phase-status124` gone vs TMPIMAGE153 census scan;
`phase-push215` present in both, grew 3302 -> 7671 B;
guard trio + ipa + muperfect unchanged;
ASSETS148 audit PRESENT 45513 B at probe (logs 8, scratch ABSENT) and at endprobe (logs 8, scratch ABSENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:55:57 -> 06:55:57: none (30 -> 30 excl. own, listdir only, no new/gone);
sibling snapshots unchanged at probe vs endprobe (audit/logs/scratch identical for status125/release127/hangsynth114/health151/assets148/stocksess26/push215/tmpimage154).

Disk watch: census-live DF_FREE_LIVE 7909314560 at probe
(census log). TMPIMAGE153 probe token 7908319232, TMPIMAGE152 probe token 7922634752, TMPIMAGE151 probe token 7930617856, TMPIMAGE150 probe token 7932739584, TMPIMAGE149 probe token 7938396160, TMPIMAGE148 probe token 7947882496, TMPIMAGE147 probe token 7954300928, TMPIMAGE146 probe token 7961772032, TMPIMAGE145 probe token 7967043584, TMPIMAGE144 probe token 7968624640, TMPIMAGE143 probe token 7971840000, TMPIMAGE142 probe token 7979261952, TMPIMAGE141 probe token 7990595584, TMPIMAGE140 probe token 7992934400 carried here in arithmetic.
Arithmetic: 7909314560-7908319232=995328
Arithmetic: 7909314560-7922634752=-13320192
Arithmetic: 7909314560-7930617856=-21303296
Arithmetic: 7909314560-7932739584=-23425024
Arithmetic: 7909314560-7938396160=-29081600
Arithmetic: 7909314560-7947882496=-38567936
Arithmetic: 7909314560-7954300928=-44986368
Arithmetic: 7909314560-7961772032=-52457472
Arithmetic: 7909314560-7967043584=-57729024
Arithmetic: 7909314560-7968624640=-59310080
Arithmetic: 7909314560-7971840000=-62525440
Arithmetic: 7909314560-7979261952=-69947392
Arithmetic: 7909314560-7990595584=-81281024
Arithmetic: 7909314560-7992934400=-83619840
Live free vs TMPIMAGE153 probe by +995328 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7909314560 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7630007
- NONZERO_TOTAL_BYTES_DU 1366777031
- ALL_PHASE_DU_TOTAL 1367099862
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7909314560

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-153 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage154` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status125/release127/hangsynth114/health151/assets148/stocksess26/push215 + own — status125/hangsynth114/health151/push215 present scratch, release127/assets148/stocksess26 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-status125 briefed ACTIVE and present; phase-release127 briefed ACTIVE but no dir at snapshot; phase-hangsynth114 briefed ACTIVE and present; phase-health151 briefed ACTIVE and present; phase-assets148 briefed ACTIVE but no dir at snapshot; phase-stocksess26 briefed ACTIVE but no dir at snapshot; phase-push215 briefed ACTIVE and present).

## Delta vs TMPIMAGE153

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE153:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE153 census scan: `phase-assets148`, `phase-hangsynth113`, `phase-health150`, `phase-release126`, `phase-status124`.
New at census snapshot scan: `phase-hangsynth114`, `phase-health151`, `phase-pitgate23`, `phase-status125`.
Changed: `phase-push215` 3302 -> 7671 (+4369).
Phase dirs excl. own 31 -> 30 (-1; +4 new -5 gone = -1; scan snapshot 30, endprobe 30).
Depth≤2 nonzero total 7731284 -> 7630007 (-101277; gone nonzero -112842 (phase-assets148 3506, phase-hangsynth113 46291, phase-release126 4370, phase-status124 58675),
new nonzero +7196 (phase-status125 7196, plus zero hangsynth114/health151/pitgate23),
push215 delta +4369,
guard/ipa/muperfect delta 0,
net -101277).
Arithmetic: 7630007-7731284=-101277
Arithmetic: 1366777031-1366878308=-101277
Arithmetic: 1367099862-1367201139=-101277
Arithmetic: 30-31=-1
Arithmetic: 6-9=-3
Arithmetic: 24-22=2
Arithmetic: 7671-3302=4369
Arithmetic: 3506+46291+4370+58675=112842
Arithmetic: 7731284-112842=7618442
Arithmetic: 7618442+7196=7625638
Arithmetic: 7625638+4369=7630007
Arithmetic: 7196+11997+1668659+117808+5816676+7671=7630007
Arithmetic: 7196+430722241+929689528+117808+6232587+7671=1366777031
Arithmetic: 1366777031+322831=1367099862
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+7671=1366769835
Arithmetic: 1366769835+7196=1366777031
DU nonzero total 1366878308 -> 1366777031 (-101277). All-phase du
total 1367201139 -> 1367099862 (-101277). Zero count 22 -> 24
(depth≤2; gone zero health150, gone nonzero assets148/hangsynth113/release126/status124, new zero hangsynth114/health151/pitgate23, new nonzero status125, push215 already nonzero).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS148 audit PRESENT 45513 B at probe and endprobe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:55:57. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.664h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.033h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.281h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.969h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.015h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.511h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.939h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.939h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.938h) |
| tmp/phase-hangsynth114 | 0 | 0 | 0 | 2026-12-12T06:55:44+02:00 | 2026-12-12T06:55:44+02:00 | ZERO (ACTIVE briefed <24h, 0.004h; new) |
| tmp/phase-health151 | 0 | 0 | 0 | 2026-12-12T06:55:03+02:00 | 2026-12-12T06:55:03+02:00 | ZERO (ACTIVE briefed <24h, 0.015h; new) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.938h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.219h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.932h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.933h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 7.932h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.515h remaining) |
| tmp/phase-pitgate23 | 0 | 0 | 0 | 2026-12-12T06:55:55+02:00 | 2026-12-12T06:55:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.000h; new) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.585h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.483h) |
| tmp/phase-push215 | 7671 | 7671 | 2 | 2026-12-12T06:54:13+02:00 | 2026-12-12T06:55:09+02:00 | ACTIVE briefed (<24h, 0.013h; grew 3302->7671) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.884h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.884h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.883h) |
| tmp/phase-status125 | 7196 | 7196 | 1 | 2026-12-12T06:54:59+02:00 | 2026-12-12T06:54:59+02:00 | ACTIVE briefed (<24h, 0.016h; new) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.883h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.096h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.483h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.583h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.893h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release127 no dir at snapshot scan; tmp/phase-assets148 no dir at snapshot scan; tmp/phase-stocksess26 no dir at snapshot scan.
Endprobe churn: none 30 -> 30 excl. own (listdir only); sibling snapshots identical probe vs endprobe.
ASSETS148 sibling audit PRESENT 45513 B at probe and at endprobe (logs 8, scratch ABSENT at both); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
4 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7630007 B; nonzero `du -sb` total
1366777031 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367099862 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.842h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.219h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.985h old); touch newest 2026-12-11T19:50:13+02:00 (11.096h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:55:57+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE153/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T06:55:57+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE153 tokens
(untouched vs TMPIMAGE153); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.511 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.015 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.515 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:55:57+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.511h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 15.015h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.515h remaining). Live depth≤2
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
status125/release127/hangsynth114/health151/assets148/stocksess26/push215/tmpimage154 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE153 hours 13.542/15.046/13.546 at
its probe, TMPIMAGE152 hours 13.565/15.069/13.569, TMPIMAGE151 hours 13.590/15.094/13.594, TMPIMAGE150 hours 13.616/15.120/13.620, TMPIMAGE149 hours 13.636/15.140/13.640, TMPIMAGE148 hours 13.663/15.167/13.667, TMPIMAGE147 hours 13.691/15.196/13.695, TMPIMAGE146 hours 13.714/15.218/13.718, TMPIMAGE145 hours 13.739/15.243/13.742, TMPIMAGE144 hours 13.761/15.266/13.765, TMPIMAGE143 hours 13.784/15.289/13.788, TMPIMAGE142 hours 13.812/15.316/13.816 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage154.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7630007,
NONZERO_TOTAL_BYTES_DU 1366777031, ALL_PHASE_DU_TOTAL 1367099862,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.511/15.015/13.515,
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
tmp/phase-release127 tmp/phase-hangsynth114
tmp/phase-health151 tmp/phase-assets148
tmp/phase-stocksess26 tmp/phase-push215
tmp/phase-tmpimage154
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-push212,
tmp/stockxbl/xbl.elf,
delta arithmetic 7630007-7731284=-101277,
1366777031-1366878308=-101277, 1367099862-1367201139=-101277,
30-31=-1, 6-9=-3, 24-22=2,
7909314560, 7908319232, 7922634752, 7930617856, 7932739584, 7938396160, 7947882496, 7954300928, 7961772032, 7967043584, 7968624640, 7971840000, 7979261952, 7990595584, 7992934400,
-101277, 4369, 112842, 995328, -13320192, -21303296, -23425024, -29081600, -38567936, -44986368, -52457472, -57729024, -59310080, -62525440, -69947392, -81281024, -83619840, 11.842, 11.219, 11.096, 8.985,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage154-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage154/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage154-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage154-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage154-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage154-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage154.py`,
`logs/phase-tmpimage154-*.log`.
