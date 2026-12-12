# TMPIMAGE142 audit — `tmp/phase-*` census #142 (REPORT ONLY)

Lane TMPIMAGE142. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage142/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage142-*.log`.
Harness: `scripts/test-tmpimage142.py`.

Sources read: `TMPIMAGE141-AUDIT.md` (29 dirs excl. own, 7 nonzero
7672624 B depth≤2 / 1366819648 B du, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 13.857h /
drivers2 15.361h / pack10 13.861h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS139-AUDIT.md` sibling
snapshot-or-absent (PRESENT 47450 B at census probe this lane,
logs 4 at probe / 4 at endprobe, scratch PRESENT; see below).
Primary evidence: `logs/phase-tmpimage142-census.log` (probe
2026-12-12T06:37:53+02:00, cutoff 2026-12-11T06:37:53+02:00;
end listdir re-check in same log 2026-12-12T06:37:55+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status117 audit ABSENT logs 1 scratch PRESENT;
release118 audit PRESENT 26105 logs 0 scratch ABSENT;
hangsynth108 audit ABSENT logs 1 scratch PRESENT;
shafix73 audit PRESENT 5637 logs 9 scratch ABSENT;
assets139 audit PRESENT 47450 logs 4 scratch PRESENT;
stockready25 audit PRESENT 11845 logs 3 scratch PRESENT;
push208 audit ABSENT logs 1 scratch PRESENT;
push207 audit PRESENT 4392 logs 3 scratch ABSENT;
push209 audit ABSENT logs 0 scratch ABSENT;
tmpimage142 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status117 phase-release118 phase-hangsynth108 phase-shafix73 phase-assets139 phase-stockready25 phase-push207 phase-push208 phase-push209 phase-tmpimage142.
Push lane derived live at probe: push208 (briefed, scratch PRESENT, audit ABSENT);
push207 audit PRESENT 4392 logs 3 scratch ABSENT (prior lane completed);
push209 ABSENT audit/logs/scratch at probe and endprobe.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
5 of 7 briefed excl. own (status117 present 9933 B, release118 no dir at snapshot, hangsynth108 present 46332 B, shafix73 no dir at snapshot, assets139 present 23131 B, stockready25 present 2493 B, push208 present 6023 B).
Own `phase-tmpimage142` excluded from counts.
Churn TMPIMAGE141 probe (06:35:12) -> this probe scan (06:37:53):
`phase-assets139`, `phase-hangsynth108`, `phase-health145`, `phase-status117`, `phase-stockready25`, `phase-push208` dirs new vs TMPIMAGE141 census;
`phase-assets138`, `phase-hangsynth107`, `phase-health144`, `phase-push207` gone vs TMPIMAGE141 census;
guard trio + ipa + muperfect unchanged;
ASSETS139 audit PRESENT 47450 at probe (logs 4 at probe / 4 at endprobe, scratch PRESENT at scan; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:37:53 -> 06:37:55: no dir new/gone (31 -> 31 excl. own, listdir only);
sibling snapshots unchanged at probe vs endprobe (census log SIBLING ENDPROBE lines).

Disk watch: census-live DF_FREE_LIVE 7979261952 at probe
(census log). TMPIMAGE141 probe token 7990595584, TMPIMAGE140 probe token 7992934400, TMPIMAGE139 probe token 8008417280, TMPIMAGE138 probe token 8010579968, TMPIMAGE137 probe token 8018886656, TMPIMAGE136 probe token 8017780736, TMPIMAGE135 probe token 8023052288, TMPIMAGE134 probe token 8030666752, TMPIMAGE133 probe token 8034557952, TMPIMAGE132 probe token 8042741760, TMPIMAGE131 probe token 8050077696, TMPIMAGE130 probe token 8066498560 carried here in arithmetic.
Arithmetic: 7979261952-7990595584=-11333632
Arithmetic: 7979261952-7992934400=-13672448
Arithmetic: 7979261952-8008417280=-29155328
Arithmetic: 7979261952-8010579968=-31318016
Arithmetic: 7979261952-8018886656=-39624704
Arithmetic: 7979261952-8017780736=-38518784
Arithmetic: 7979261952-8023052288=-43790336
Arithmetic: 7979261952-8030666752=-51404800
Arithmetic: 7979261952-8034557952=-55296000
Arithmetic: 7979261952-8042741760=-63479808
Arithmetic: 7979261952-8050077696=-70815744
Arithmetic: 7979261952-8066498560=-87236608
Live free vs TMPIMAGE141 probe by -11333632 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7979261952 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 9
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7703052
- NONZERO_TOTAL_BYTES_DU 1366850076
- ALL_PHASE_DU_TOTAL 1367172907
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7979261952

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-141 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2, and unbriefed `phase-health145` 0 B).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts (this probe: phase-flash-pit.txt, phase-mcfgint-validate.txt, phase-push42-tree.txt). Own scratch `phase-tmpimage142` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status117/release118/hangsynth108/shafix73/assets139/stockready25/push208 derived live push208 + own — present as dir at snapshot: 5 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-assets139/hangsynth108/push208/status117/stockready25 briefed ACTIVE and present; phase-release118/shafix73 briefed ACTIVE but no dir at snapshot; phase-health145 not briefed this lane).

## Delta vs TMPIMAGE141

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE141:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE141 census snapshot: `phase-assets138`, `phase-hangsynth107`, `phase-health144`, `phase-push207`.
New at census snapshot scan: `phase-assets139`, `phase-hangsynth108`, `phase-health145`, `phase-status117`, `phase-stockready25`, `phase-push208`.
Phase dirs excl. own 29 -> 31 (+2; +6 new -4 gone = +2; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7672624 -> 7703052 (+30428; gone nonzero +57484,
new nonzero +87912 (phase-assets139 23131 + phase-hangsynth108 46332 + phase-status117 9933 + phase-stockready25 2493 + phase-push208 6023),
net +30428).
Arithmetic: 7703052-7672624=30428
Arithmetic: 1366850076-1366819648=30428
Arithmetic: 1367172907-1367142479=30428
Arithmetic: 31-29=2
Arithmetic: 9-7=2
Arithmetic: 22-22=0
Arithmetic: 23131+46332+9933+2493+6023=87912
Arithmetic: 2814+49152+5518=57484
Arithmetic: 87912-57484=30428
Arithmetic: 7672624-57484=7615140
Arithmetic: 7615140+87912=7703052
Arithmetic: 1366819648-57484=1366762164
Arithmetic: 1366762164+87912=1366850076
Arithmetic: 1367142479-57484=1367084995
Arithmetic: 1367084995+87912=1367172907
Arithmetic: 23131+11997+1668659+46332+117808+5816676+6023+9933+2493=7703052
Arithmetic: 23131+430722241+929689528+46332+117808+6232587+6023+9933+2493=1366850076
Arithmetic: 1366850076+322831=1367172907
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 7497332+117808=7615140
Arithmetic: 7615140+57484=7672624
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+3251=1366765415
DU nonzero total 1366819648 -> 1366850076 (+30428). All-phase du
total 1367142479 -> 1367172907 (+30428). Zero count 22 -> 22
(depth≤2; gone zero health144 + nonzero assets138/hangsynth107/push207, new zero health145 + nonzero assets139/hangsynth108/status117/stockready25/push208).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS139 audit PRESENT 47450 at probe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:37:53. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets139 | 23131 | 23131 | 2 | 2026-12-12T06:37:26+02:00 | 2026-12-12T06:37:26+02:00 | ACTIVE (briefed, 0.008h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.316h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.812h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth108 | 46332 | 46332 | 1 | 2026-12-12T06:37:36+02:00 | 2026-12-12T06:37:36+02:00 | ACTIVE (briefed, 0.005h) |
| tmp/phase-health145 | 0 | 0 | 0 | 2026-12-12T06:37:52+02:00 | 2026-12-12T06:37:52+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.919h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.816h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push208 | 6023 | 6023 | 1 | 2026-12-12T06:36:08+02:00 | 2026-12-12T06:36:56+02:00 | ACTIVE (briefed, 0.016h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status117 | 9933 | 9933 | 1 | 2026-12-12T06:37:00+02:00 | 2026-12-12T06:37:00+02:00 | ACTIVE (briefed, 0.015h) |
| tmp/phase-stockready25 | 2493 | 2493 | 1 | 2026-12-12T06:37:53+02:00 | 2026-12-12T06:37:53+02:00 | ACTIVE (briefed, 0.000h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release118, tmp/phase-shafix73 no dir at snapshot scan.
Endprobe churn: no dir new/gone 31 -> 31 excl. own (listdir only); sibling snapshots identical probe vs endprobe.
ASSETS139 sibling audit PRESENT 47450 at probe (logs 4 at probe / 4 at endprobe, scratch PRESENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 9,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
5 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7703052 B; nonzero `du -sb` total
1366850076 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367172907 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.541h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.919h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.684h old); touch newest 2026-12-11T19:50:13+02:00 (10.795h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:37:53+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE141/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T06:37:53+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE141 tokens
(untouched vs TMPIMAGE141); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.812 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.316 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.816 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:37:53+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.812h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 15.316h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.816h remaining). Live depth≤2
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
status117/release118/hangsynth108/shafix73/assets139/stockready25/push208/tmpimage142 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE141 hours 13.857/15.361/13.861 at
its probe, TMPIMAGE140 hours 13.883/15.387/13.887, TMPIMAGE139 hours 13.908/15.412/13.912 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage142.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 9,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7703052,
NONZERO_TOTAL_BYTES_DU 1366850076, ALL_PHASE_DU_TOTAL 1367172907,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.812/15.316/13.816,
prior 13.857/15.361/13.861,
prior 13.883/15.387/13.887,
prior 13.908/15.412/13.912,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status117
tmp/phase-release118 tmp/phase-hangsynth108
tmp/phase-shafix73 tmp/phase-assets139
tmp/phase-stockready25 tmp/phase-push208
tmp/phase-tmpimage142 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets138
tmp/phase-hangsynth107 tmp/phase-health144
tmp/phase-push207,
tmp/stockxbl/xbl.elf,
delta arithmetic 7703052-7672624=30428,
1366850076-1366819648=30428, 1367172907-1367142479=30428,
31-29=2, 9-7=2, 22-22=0,
7979261952, 7990595584, 7992934400, 8008417280, 8010579968, 8018886656, 8017780736, 8023052288, 8030666752, 8034557952, 8042741760, 8050077696, 8066498560,
87912, 23131, 46332, 9933, 2493, 6023, 57484, 2814, 49152, 5518, 30428, -11333632, -13672448, -29155328, -31318016, -39624704, -38518784, -43790336, -51404800, -55296000, -63479808, -70815744, -87236608, 10.919, 10.795, 8.684, 11.541,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage142-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage142/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage142-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage142-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage142-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage142-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage142.py`,
`logs/phase-tmpimage142-*.log`.
