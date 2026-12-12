# TMPIMAGE137 audit — `tmp/phase-*` census #137 (REPORT ONLY)

Lane TMPIMAGE137. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage137/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage137-*.log`.
Harness: `scripts/test-tmpimage137.py`.

Sources read: `TMPIMAGE136-AUDIT.md` (30 dirs excl. own, 4 nonzero
7615140 B depth≤2 / 1366762164 B du at its snapshot, 26 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.009h /
drivers2 15.513h / pack10 14.012h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS133-AUDIT.md` sibling
snapshot-or-absent (PRESENT 41479 B at census probe this lane,
logs 8 at probe / 8 at endprobe, scratch ABSENT at probe; see below).
Primary evidence: `logs/phase-tmpimage137-census.log` (probe
2026-12-12T06:28:02+02:00, cutoff 2026-12-11T06:28:02+02:00;
end listdir re-check in same log 2026-12-12T06:28:03+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status112 audit PRESENT 44443 logs 5 scratch ABSENT;
release113 audit PRESENT 27991 logs 1 scratch PRESENT;
hangsynth105 audit ABSENT logs 1 scratch PRESENT;
health140 audit PRESENT 26587 logs 19 scratch ABSENT;
assets133 audit PRESENT 41479 logs 8 scratch ABSENT;
stocksess23 audit PRESENT 14605 logs 5 scratch ABSENT;
push205 audit ABSENT logs 0 scratch ABSENT;
tmpimage137 audit ABSENT logs 0 scratch PRESENT;
ACTIVE_NAMES phase-status112 phase-release113 phase-hangsynth105 phase-health140 phase-assets133 phase-stocksess23 phase-push205 phase-tmpimage137.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
2 of 7 briefed excl. own (status112 no dir at snapshot, release113 present 0 B, hangsynth105 present 0 B, health140 no dir at snapshot, assets133 no dir at snapshot, stocksess23 no dir at snapshot, push205 no dir at snapshot).
Own `phase-tmpimage137` excluded from counts.
Churn TMPIMAGE136 probe (06:26:06) -> this probe scan (06:28:02):
`phase-assets134`, `phase-hangsynth105`, `phase-health141`, `phase-release113` dirs new vs TMPIMAGE136 census;
`phase-assets133`, `phase-health140`, `phase-push204`, `phase-status112`, `phase-stocksess23` gone vs TMPIMAGE136 census;
guard trio + ipa + muperfect unchanged;
ASSETS133 audit PRESENT 41479 B at probe (logs 8 at probe / 8 at endprobe, scratch ABSENT at scan; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:28:02 -> 06:28:03: no dir new/gone (29 -> 29 excl. own, listdir only);
sibling snapshots unchanged at probe vs endprobe (census log SIBLING ENDPROBE lines, all 8 stems identical).

Disk watch: census-live DF_FREE_LIVE 8018886656 at probe
(census log). TMPIMAGE136 probe token 8017780736, TMPIMAGE135 probe token 8023052288, TMPIMAGE134 probe token 8030666752, TMPIMAGE133 probe token 8034557952, TMPIMAGE132 probe token 8042741760, TMPIMAGE131 probe token 8050077696, TMPIMAGE130 probe token 8066498560 carried here in arithmetic.
Arithmetic: 8018886656-8017780736=1105920
Arithmetic: 8018886656-8023052288=-4165632
Arithmetic: 8018886656-8030666752=-11780096
Arithmetic: 8018886656-8034557952=-15671296
Arithmetic: 8018886656-8042741760=-23855104
Arithmetic: 8018886656-8050077696=-31191040
Arithmetic: 8018886656-8066498560=-47611904
Live free vs TMPIMAGE136 probe by 1105920 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8018886656 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7618520
- NONZERO_TOTAL_BYTES_DU 1366765544
- ALL_PHASE_DU_TOTAL 1367088375
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8018886656

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-136 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2, and briefed `phase-release113`/`phase-hangsynth105` 0 B).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts (this probe: phase-flash-pit.txt, phase-mcfgint-validate.txt, phase-push42-tree.txt). Own scratch `phase-tmpimage137` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status112/release113/hangsynth105/health140/assets133/stocksess23/push205 + own — present as dir at snapshot: 2 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-assets134, phase-health141, not briefed ACTIVE this lane; phase-release113/hangsynth105 briefed ACTIVE and present; phase-status112/health140/assets133/stocksess23/push205 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE136

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE136:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE136 census snapshot: `phase-assets133`, `phase-health140`, `phase-push204`, `phase-status112`, `phase-stocksess23`.
New at census snapshot scan: `phase-assets134`, `phase-hangsynth105`, `phase-health141`, `phase-release113`.
Phase dirs excl. own 30 -> 29 (-1; +4 new -5 gone = -1; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7615140 -> 7618520 (+3380; gone nonzero +0,
new nonzero +3380 (phase-assets134),
net +3380).
Arithmetic: 7618520-7615140=3380
Arithmetic: 1366765544-1366762164=3380
Arithmetic: 1367088375-1367084995=3380
Arithmetic: 29-30=-1
Arithmetic: 5-4=1
Arithmetic: 24-26=-2
Arithmetic: 3380+11997+1668659+117808+5816676=7618520
Arithmetic: 3380+430722241+929689528+117808+6232587=1366765544
Arithmetic: 1366765544+322831=1367088375
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 7615140+3380=7618520
Arithmetic: 1366762164+3380=1366765544
Arithmetic: 1367084995+3380=1367088375
Arithmetic: 0+3380=3380
DU nonzero total 1366762164 -> 1366765544 (+3380). All-phase du
total 1367084995 -> 1367088375 (+3380). Zero count 26 -> 24
(depth≤2; gone zero assets133/health140/push204/status112/stocksess23, new nonzero assets134 + zero hangsynth105/health141/release113).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS133 audit PRESENT 41479 B at probe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:28:02. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets134 | 3380 | 3380 | 1 | 2026-12-12T06:27:50+02:00 | 2026-12-12T06:27:50+02:00 | ACTIVE-UNKNOWN (<24h, 0.003h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.481h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.976h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth105 | 0 | 0 | 0 | 2026-12-12T06:27:55+02:00 | 2026-12-12T06:27:55+02:00 | ACTIVE (briefed, ZERO depth≤2) |
| tmp/phase-health141 | 0 | 0 | 0 | 2026-12-12T06:28:00+02:00 | 2026-12-12T06:28:00+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.754h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.980h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-release113 | 0 | 0 | 0 | 2026-12-12T06:27:08+02:00 | 2026-12-12T06:27:08+02:00 | ACTIVE (briefed, ZERO depth≤2) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status112, tmp/phase-health140, tmp/phase-assets133, tmp/phase-stocksess23, tmp/phase-push205 no dir at snapshot scan.
Endprobe churn: no dir new/gone 29 -> 29 excl. own (listdir only); sibling snapshots identical probe vs endprobe.
ASSETS133 sibling audit PRESENT 41479 B at probe (logs 8 at probe / 8 at endprobe, scratch ABSENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
2 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7618520 B; nonzero `du -sb` total
1366765544 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367088375 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.377h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.754h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.519h old); touch newest 2026-12-11T19:50:13+02:00 (10.630h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:28:02+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE136/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T06:28:02+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE136 tokens
(untouched vs TMPIMAGE136); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.976 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.481 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.980 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:28:02+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.976h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 15.481h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.980h remaining). Live depth≤2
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
status112/release113/hangsynth105/health140/assets133/stocksess23/push205/tmpimage137 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE136 hours 14.009/15.513/14.012 at
its probe, TMPIMAGE135 hours 14.037/15.541/14.041, TMPIMAGE134 hours 14.061/15.566/14.065 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage137.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7618520,
NONZERO_TOTAL_BYTES_DU 1366765544, ALL_PHASE_DU_TOTAL 1367088375,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.976/15.481/13.980,
prior 14.009/15.513/14.012,
prior 14.037/15.541/14.041,
prior 14.061/15.566/14.065,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status112
tmp/phase-release113 tmp/phase-hangsynth105
tmp/phase-health140 tmp/phase-assets133
tmp/phase-stocksess23 tmp/phase-push205
tmp/phase-tmpimage137 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets134
tmp/phase-health141 tmp/phase-push204,
tmp/stockxbl/xbl.elf,
delta arithmetic 7618520-7615140=3380,
1366765544-1366762164=3380, 1367088375-1367084995=3380,
29-30=-1, 5-4=1, 24-26=-2,
8018886656, 8017780736, 8023052288, 8030666752, 8034557952, 8042741760, 8050077696, 8066498560,
3380, 1105920, -4165632, -11780096, -15671296, -23855104, -31191040, -47611904, 10.754, 10.630, 8.519, 11.377,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage137-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage137/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage137-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage137-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage137-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage137-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage137.py`,
`logs/phase-tmpimage137-*.log`.

