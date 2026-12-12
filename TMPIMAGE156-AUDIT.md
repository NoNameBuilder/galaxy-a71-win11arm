# TMPIMAGE156 audit — `tmp/phase-*` census #156 (REPORT ONLY)

Lane TMPIMAGE156. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage156/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage156-*.log`.
Harness: `scripts/test-tmpimage156.py`.

Sources read: `TMPIMAGE155-AUDIT.md` (31 dirs excl. own, 6 nonzero
7652576 B depth≤2 / 1366799600 B du, 25 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 13.490h /
drivers2 14.994h / pack10 13.494h remaining then at
2026-12-12T06:57:12+02:00, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS150-AUDIT.md` sibling
snapshot-or-absent (ABSENT at probe and at endprobe this lane,
logs 3, scratch PRESENT; see below).
Primary evidence: `logs/phase-tmpimage156-census.log` (probe
2026-12-12T06:59:05+02:00, cutoff 2026-12-11T06:59:05+02:00;
end listdir re-check in same log 2026-12-12T06:59:06+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status126 audit ABSENT logs 1 scratch PRESENT;
release129 audit PRESENT 30781 logs 2 scratch PRESENT;
hangsynth115 audit ABSENT logs 1 scratch PRESENT;
health153 audit PRESENT 18056 logs 20 scratch ABSENT;
assets150 audit ABSENT logs 3 scratch PRESENT;
photorec24 audit ABSENT logs 2 scratch PRESENT;
push216 audit ABSENT logs 1 scratch PRESENT;
tmpimage156 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status126 phase-release129 phase-hangsynth115 phase-health153 phase-assets150 phase-photorec24 phase-push216 phase-tmpimage156.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
6 of 7 briefed slots excl. own (status126 present 0 B, release129 present 30601 B, hangsynth115 present 0 B, assets150 present 3237 B, photorec24 present 0 B, push216 present 0 B; health153 no dir at snapshot).
Own `phase-tmpimage156` excluded from counts.
Churn TMPIMAGE155 probe (06:57:12) -> this probe scan (06:59:05):
`phase-assets150`, `phase-hangsynth115`, `phase-photorec24`, `phase-release129`, `phase-status126` dirs new at census snapshot vs TMPIMAGE155 census;
`phase-assets149`, `phase-devsess26`, `phase-health152`, `phase-release128`, `phase-status125` gone vs TMPIMAGE155 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS150 audit ABSENT at probe (logs 3, scratch PRESENT) and at endprobe (logs 3, scratch PRESENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:59:05 -> 06:59:06: none (31 -> 31 excl. own, listdir only, no new/gone);
sibling snapshots unchanged at probe vs endprobe (audit/logs/scratch identical for status126/release129/hangsynth115/health153/assets150/photorec24/push216/tmpimage156).

Disk watch: census-live DF_FREE_LIVE 7903961088 at probe
(census log). TMPIMAGE155 probe token 7908208640, TMPIMAGE154 probe token 7909314560, TMPIMAGE153 probe token 7908319232, TMPIMAGE152 probe token 7922634752, TMPIMAGE151 probe token 7930617856, TMPIMAGE150 probe token 7932739584, TMPIMAGE149 probe token 7938396160, TMPIMAGE148 probe token 7947882496, TMPIMAGE147 probe token 7954300928, TMPIMAGE146 probe token 7961772032, TMPIMAGE145 probe token 7967043584, TMPIMAGE144 probe token 7968624640, TMPIMAGE143 probe token 7971840000, TMPIMAGE142 probe token 7979261952, TMPIMAGE141 probe token 7990595584, TMPIMAGE140 probe token 7992934400 carried here in arithmetic.
Arithmetic: 7903961088-7908208640=-4247552
Arithmetic: 7903961088-7909314560=-5353472
Arithmetic: 7903961088-7908319232=-4358144
Arithmetic: 7903961088-7922634752=-18673664
Arithmetic: 7903961088-7930617856=-26656768
Arithmetic: 7903961088-7932739584=-28778496
Arithmetic: 7903961088-7938396160=-34435072
Arithmetic: 7903961088-7947882496=-43921408
Arithmetic: 7903961088-7954300928=-50339840
Arithmetic: 7903961088-7961772032=-57810944
Arithmetic: 7903961088-7967043584=-63082496
Arithmetic: 7903961088-7968624640=-64663552
Arithmetic: 7903961088-7971840000=-67878912
Arithmetic: 7903961088-7979261952=-75300864
Arithmetic: 7903961088-7990595584=-86634496
Arithmetic: 7903961088-7992934400=-88973312
Live free vs TMPIMAGE155 probe by -4247552 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7903961088 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7648978
- NONZERO_TOTAL_BYTES_DU 1366796002
- ALL_PHASE_DU_TOTAL 1367118833
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7903961088

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-155 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage156` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status126/release129/hangsynth115/health153/assets150/photorec24/push216 + own — status126/release129/hangsynth115/assets150/photorec24/push216 present scratch, health153 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-status126 briefed ACTIVE and present; phase-release129 briefed ACTIVE and present; phase-hangsynth115 briefed ACTIVE and present; phase-health153 briefed ACTIVE but no dir at snapshot; phase-assets150 briefed ACTIVE and present; phase-photorec24 briefed ACTIVE and present; phase-push216 briefed ACTIVE and present).

## Delta vs TMPIMAGE155

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE155:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE155 census scan: `phase-assets149`, `phase-devsess26`, `phase-health152`, `phase-release128`, `phase-status125`.
New at census snapshot scan: `phase-assets150`, `phase-hangsynth115`, `phase-photorec24`, `phase-release129`, `phase-status126`.
Changed: none among continuing nonzero dirs (push216 0 unchanged, guard/ipa/muperfect unchanged).
Phase dirs excl. own 31 -> 31 (0; +5 new -5 gone = 0; scan snapshot 31, endprobe 31).
Depth≤2 nonzero total 7652576 -> 7648978 (-3598; gone nonzero -37436 (phase-assets149 30240 + phase-status125 7196),
new nonzero +33838 (phase-assets150 3237 + phase-release129 30601, plus zero hangsynth115/photorec24/status126),
guard/ipa/muperfect/push216 delta 0,
net -3598).
Arithmetic: 7648978-7652576=-3598
Arithmetic: 1366796002-1366799600=-3598
Arithmetic: 1367118833-1367122431=-3598
Arithmetic: 31-31=0
Arithmetic: 6-6=0
Arithmetic: 25-25=0
Arithmetic: 3237+30601=33838
Arithmetic: 33838-37436=-3598
Arithmetic: 30240+7196=37436
Arithmetic: 7652576-37436=7615140
Arithmetic: 7615140+33838=7648978
Arithmetic: 3237+11997+1668659+117808+5816676+30601=7648978
Arithmetic: 3237+430722241+929689528+117808+6232587+30601=1366796002
Arithmetic: 1366796002+322831=1367118833
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+3237=1366765401
Arithmetic: 1366765401+30601=1366796002
DU nonzero total 1366799600 -> 1366796002 (-3598). All-phase du
total 1367122431 -> 1367118833 (-3598). Zero count 25 -> 25
(depth≤2; gone zero devsess26/health152/release128, gone nonzero assets149/status125, new zero hangsynth115/photorec24/status126, new nonzero assets150/release129).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS150 audit ABSENT at probe and endprobe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:59:05. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.716h) |
| tmp/phase-assets150 | 3237 | 3237 | 1 | 2026-12-12T06:58:43+02:00 | 2026-12-12T06:58:43+02:00 | ACTIVE briefed (<24h, 0.006h; new) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.085h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.333h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.021h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.963h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.459h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.991h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.991h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.990h) |
| tmp/phase-hangsynth115 | 0 | 0 | 0 | 2026-12-12T06:58:46+02:00 | 2026-12-12T06:58:46+02:00 | ZERO (ACTIVE briefed <24h, 0.005h; new) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.990h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.272h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.984h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.985h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 7.984h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.463h remaining) |
| tmp/phase-photorec24 | 0 | 0 | 0 | 2026-12-12T06:58:59+02:00 | 2026-12-12T06:58:59+02:00 | ZERO (ACTIVE briefed <24h, 0.002h; new) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.637h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.535h) |
| tmp/phase-push216 | 0 | 0 | 0 | 2026-12-12T06:56:40+02:00 | 2026-12-12T06:56:40+02:00 | ZERO (ACTIVE briefed <24h, 0.040h) |
| tmp/phase-release129 | 30601 | 30601 | 1 | 2026-12-12T06:58:09+02:00 | 2026-12-12T06:58:16+02:00 | ACTIVE briefed (<24h, 0.013h; new) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.936h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.936h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.935h) |
| tmp/phase-status126 | 0 | 0 | 0 | 2026-12-12T06:58:48+02:00 | 2026-12-12T06:58:48+02:00 | ZERO (ACTIVE briefed <24h, 0.005h; new) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.935h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.148h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.535h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.635h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.945h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-health153 no dir at snapshot scan.
Endprobe churn: none 31 -> 31 excl. own (listdir only); sibling snapshots identical probe vs endprobe.
ASSETS150 sibling audit ABSENT at probe and at endprobe (logs 3, scratch PRESENT at both); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
6 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7648978 B; nonzero `du -sb` total
1366796002 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367118833 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.894h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.272h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.037h old); touch newest 2026-12-11T19:50:13+02:00 (11.148h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:59:05+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE155/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T06:59:05+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE155 tokens
(untouched vs TMPIMAGE155); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.459 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.963 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.463 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:59:05+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.459h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.963h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.463h remaining). Live depth≤2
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
status126/release129/hangsynth115/health153/assets150/photorec24/push216/tmpimage156 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE155 hours 13.490/14.994/13.494 at
its probe, TMPIMAGE154 hours 13.511/15.015/13.515, TMPIMAGE153 hours 13.542/15.046/13.546, TMPIMAGE152 hours 13.565/15.069/13.569, TMPIMAGE151 hours 13.590/15.094/13.594, TMPIMAGE150 hours 13.616/15.120/13.620, TMPIMAGE149 hours 13.636/15.140/13.640, TMPIMAGE148 hours 13.663/15.167/13.667, TMPIMAGE147 hours 13.691/15.196/13.695, TMPIMAGE146 hours 13.714/15.218/13.718, TMPIMAGE145 hours 13.739/15.243/13.742, TMPIMAGE144 hours 13.761/15.266/13.765, TMPIMAGE143 hours 13.784/15.289/13.788, TMPIMAGE142 hours 13.812/15.316/13.816 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage156.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7648978,
NONZERO_TOTAL_BYTES_DU 1366796002, ALL_PHASE_DU_TOTAL 1367118833,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.459/14.963/13.463,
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
ACTIVE dirname tokens tmp/phase-status126
tmp/phase-release129 tmp/phase-hangsynth115
tmp/phase-health153 tmp/phase-assets150
tmp/phase-photorec24 tmp/phase-push216
tmp/phase-tmpimage156
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-status125,
tmp/stockxbl/xbl.elf,
delta arithmetic 7648978-7652576=-3598,
1366796002-1366799600=-3598, 1367118833-1367122431=-3598,
31-31=0, 6-6=0, 25-25=0,
7903961088, 7908208640, 7909314560, 7908319232, 7922634752, 7930617856, 7932739584, 7938396160, 7947882496, 7954300928, 7961772032, 7967043584, 7968624640, 7971840000, 7979261952, 7990595584, 7992934400,
-3598, 33838, -4247552, -5353472, -4358144, -18673664, -26656768, -28778496, -34435072, -43921408, -50339840, -57810944, -63082496, -64663552, -67878912, -75300864, -86634496, -88973312, 11.894, 11.272, 11.148, 9.037,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage156-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage156/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage156-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage156-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage156-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage156-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage156.py`,
`logs/phase-tmpimage156-*.log`.
