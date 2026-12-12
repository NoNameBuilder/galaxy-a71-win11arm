# TMPIMAGE113 audit — `tmp/phase-*` census #113 (REPORT ONLY)

Lane TMPIMAGE113. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage113/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage113-*.log`.
Harness: `scripts/test-tmpimage113.py`.

Sources read: `TMPIMAGE112-AUDIT.md` (29 dirs excl. own, 6 nonzero
7659179 B depth≤2 / 1366806203 B du at its snapshot, 23 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.801h /
drivers2 16.306h / pack10 14.805h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS111-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe and siblingfix probe, logs 1, scratch PRESENT).
Primary evidence: `logs/phase-tmpimage113-census.log` (probe
2026-12-12T05:40:07+02:00, cutoff 2026-12-11T05:40:07+02:00;
end listdir re-check in same log 2026-12-12T05:40:09+02:00,
names/mtimes only, no sizes).
Sibling fix probe: `logs/phase-tmpimage113-siblingfix.log`
(2026-12-12T05:40:14+02:00, hangsynth87 dir appeared after scan).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status96 audit ABSENT logs 1 scratch PRESENT;
release93 audit PRESENT 27452 logs 0 scratch ABSENT;
hangsynth87 audit ABSENT logs 0 scratch ABSENT (at scan; PRESENT 0 B at endprobe/siblingfix, logs 1 by siblingfix);
health122 audit PRESENT 16358 logs 18 scratch ABSENT;
assets111 audit ABSENT logs 1 scratch PRESENT;
devsess18 audit ABSENT logs 1 scratch PRESENT;
push188 audit ABSENT logs 2 scratch PRESENT;
tmpimage113 audit ABSENT logs 1 scratch PRESENT (2 by siblingfix);
status95 audit PRESENT 44567 logs 5 scratch ABSENT;
release92 audit PRESENT 27897 logs 5 scratch ABSENT;
hangsynth86 audit ABSENT logs 6 scratch ABSENT;
health121 audit PRESENT 16072 logs 18 scratch ABSENT;
assets110 audit PRESENT 21894 logs 8 scratch ABSENT;
stocksess17 audit PRESENT 12782 logs 5 scratch ABSENT;
push187 audit PRESENT 4179 logs 3 scratch ABSENT;
tmpimage112 audit PRESENT 19555 logs 7 scratch ABSENT.
ACTIVE_NAMES phase-status96 phase-release93 phase-hangsynth87 phase-health122 phase-assets111 phase-devsess18 phase-push188 phase-tmpimage113.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed excl. own (status96 present 0 B;
release93 no dir at snapshot;
hangsynth87 no dir at snapshot scan, appeared 0 B by endprobe;
health122 no dir at snapshot;
assets111 present 0 B;
devsess18 present 6326 B;
push188 present 4212 B).
Own `phase-tmpimage113` excluded from counts.
Churn TMPIMAGE112 probe (05:38:32) -> this probe scan (05:40:07):
`phase-assets111` 0 B, `phase-devsess18` 6326 B,
`phase-push188` 4212 B, `phase-status96` 0 B dirs new vs TMPIMAGE112 census;
`phase-assets110`, `phase-hangsynth86`, `phase-health121`, `phase-release92` gone vs TMPIMAGE112 census;
guard trio + ipa + muperfect unchanged;
ASSETS111 audit ABSENT at probe (logs 1, scratch PRESENT; sibling snapshot-or-absent).
Churn volatile during census minutes — snapshot only.
Endprobe churn 05:40:07 -> 05:40:09: `phase-hangsynth87` new (0 B by siblingfix);
29 dirs excl. own at census snapshot -> 30 at endprobe
(listdir only, -0 +1).

Disk watch: census-live DF_FREE_LIVE 8161370112 at probe
(census log). TMPIMAGE112 probe token 8157925376, TMPIMAGE111 probe token 8160088064, TMPIMAGE110 probe token 8168878080, TMPIMAGE109 probe token 8172888064, TMPIMAGE108 probe token 8177037312, TMPIMAGE107 probe token 8185745408, TMPIMAGE106 probe token 8195440640 carried here in arithmetic.
Arithmetic: 8161370112-8157925376=3444736
Arithmetic: 8161370112-8160088064=1282048
Arithmetic: 8161370112-8168878080=-7507968
Arithmetic: 8161370112-8172888064=-11517952
Arithmetic: 8161370112-8177037312=-15667200
Arithmetic: 8161370112-8185745408=-24375296
Arithmetic: 8161370112-8195440640=-34070528
Live free above TMPIMAGE112 probe by 3444736 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8161370112 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7625678
- NONZERO_TOTAL_BYTES_DU 1366772702
- ALL_PHASE_DU_TOTAL 1367095533
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8161370112

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-112 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage113` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status96/release93/hangsynth87/health122/assets111/devsess18/push188 + own — present as dir at snapshot: 4 of 7);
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
not briefed ACTIVE this lane; phase-assets111 now briefed ACTIVE this lane).

## Delta vs TMPIMAGE112

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE112:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE112 census snapshot: `phase-assets110` 3731,
`phase-hangsynth86` 40308, `phase-health121` 0, `phase-release92` 0.
New at census snapshot scan: `phase-assets111` 0, `phase-devsess18` 6326, `phase-push188` 4212, `phase-status96` 0.
Phase dirs excl. own 29 -> 29 (+4 new -4 gone = 0; scan snapshot, hangsynth87 +1 by endprobe extra).
Depth≤2 nonzero total 7659179 -> 7625678 (-33501; new nonzero +10538,
gone nonzero -44039,
net -33501).
Arithmetic: 6326+4212=10538
Arithmetic: 3731+40308=44039
Arithmetic: 10538-44039=-33501
Arithmetic: 7625678-7659179=-33501
Arithmetic: 1366772702-1366806203=-33501
Arithmetic: 1367095533-1367129034=-33501
Arithmetic: 29-29=0
Arithmetic: 6-6=0
Arithmetic: 23-23=0
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 6326+11997+1668659+117808+5816676+4212=7625678
Arithmetic: 6326+430722241+929689528+117808+6232587+4212=1366772702
Arithmetic: 1366772702+322831=1367095533
DU nonzero total 1366806203 -> 1366772702 (-33501). All-phase du
total 1367129034 -> 1367095533 (-33501). Zero count 23 -> 23
(depth≤2; new zero assets111/status96, gone zero health121/release92, other zero unchanged, new nonzero devsess18/push188, gone nonzero assets110/hangsynth86).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:40:07. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets111 | 0 | 0 | 0 | 2026-12-12T05:39:12+02:00 | 2026-12-12T05:39:12+02:00 | ACTIVE ZERO (briefed) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-devsess18 | 6326 | 6326 | 1 | 2026-12-12T05:40:05+02:00 | 2026-12-12T05:40:05+02:00 | ACTIVE (briefed) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.279h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.775h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.956h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.779h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push188 | 4212 | 4212 | 2 | 2026-12-12T05:38:42+02:00 | 2026-12-12T05:38:42+02:00 | ACTIVE (briefed) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status96 | 0 | 0 | 0 | 2026-12-12T05:40:02+02:00 | 2026-12-12T05:40:02+02:00 | ACTIVE ZERO (briefed) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release93, tmp/phase-hangsynth87, tmp/phase-health122 no dir at snapshot scan (hangsynth87 by endprobe).
Endprobe churn: phase-hangsynth87 new 0 B after census snapshot scan (listdir only; siblingfix).
ASSETS111 sibling audit ABSENT at probe (logs 1, scratch PRESENT); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
4 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7625678 B; nonzero `du -sb` total
1366772702 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367095533 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (10.578h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.956h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.721h old); touch newest 2026-12-11T19:50:13+02:00 (9.832h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:40:07+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE112/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:40:07 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE112 tokens
(untouched vs TMPIMAGE112); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.775 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.279 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.779 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:40:07+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.775h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.279h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.779h). Live depth≤2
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
status96/release93/hangsynth87/health122/assets111/devsess18/push188/tmpimage113/status95 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE112 hours 14.801/16.306/14.805 at
its probe, TMPIMAGE111 hours 14.818/16.323/14.822 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage113.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7625678,
NONZERO_TOTAL_BYTES_DU 1366772702, ALL_PHASE_DU_TOTAL 1367095533,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.775/16.279/14.779,
prior 14.801/16.306/14.805,
prior 14.818/16.323/14.822,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status96
tmp/phase-release93 tmp/phase-hangsynth87
tmp/phase-health122 tmp/phase-assets111
tmp/phase-devsess18 tmp/phase-push188
tmp/phase-tmpimage113 tmp/phase-tmpimage112
tmp/phase-status95 tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/stockxbl/xbl.elf,
delta arithmetic 7625678-7659179=-33501,
1366772702-1366806203=-33501, 1367095533-1367129034=-33501,
29-29=0, 6-6=0, 23-23=0,
6326+4212=10538, 3731+40308=44039, 10538-44039=-33501,
8161370112, 8157925376, 8160088064, 8168878080, 8172888064, 8177037312, 8185745408, 8195440640,
44567, 27897, 16358, 27452, 16072, 21894, 12782, 4179, 19555, 6326, 4212, 10538, 44039, -33501, 3444736, 9.956, 9.832, 7.721, 10.578,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage113-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage113/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage113-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage113-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage113-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage113-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage113.py`,
`logs/phase-tmpimage113-*.log`.
