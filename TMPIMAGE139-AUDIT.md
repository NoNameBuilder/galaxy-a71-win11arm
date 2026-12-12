# TMPIMAGE139 audit — `tmp/phase-*` census #139 (REPORT ONLY)

Lane TMPIMAGE139. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage139/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage139-*.log`.
Harness: `scripts/test-tmpimage139.py`.

Sources read: `TMPIMAGE138-AUDIT.md` (28 dirs excl. own, 6 nonzero
7628134 B depth≤2 / 1366775158 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 13.941h /
drivers2 15.445h / pack10 13.945h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS136-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe this lane,
logs 3 at probe / 3 at endprobe, scratch PRESENT at probe; see below).
Primary evidence: `logs/phase-tmpimage139-census.log` (probe
2026-12-12T06:32:07+02:00, cutoff 2026-12-11T06:32:07+02:00;
end listdir re-check in same log 2026-12-12T06:32:08+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status114 audit PRESENT 45274 logs 5 scratch ABSENT;
release115 audit ABSENT logs 0 scratch ABSENT;
hangsynth106 audit ABSENT logs 0 scratch PRESENT;
health142 audit ABSENT logs 17 scratch PRESENT;
assets136 audit ABSENT logs 3 scratch PRESENT;
photorec21 audit PRESENT 12235 logs 6 scratch ABSENT;
push206 audit ABSENT logs 0 scratch PRESENT;
tmpimage139 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status114 phase-release115 phase-hangsynth106 phase-health142 phase-assets136 phase-photorec21 phase-push206 phase-tmpimage139.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed excl. own (status114 no dir at snapshot, release115 no dir at snapshot, hangsynth106 present 53896 B, health142 present 0 B, assets136 present 2747 B, photorec21 no dir at snapshot, push206 present 58762 B).
Own `phase-tmpimage139` excluded from counts.
Churn TMPIMAGE138 probe (06:30:10) -> this probe scan (06:32:07):
`phase-assets136`, `phase-hangsynth106`, `phase-health142` dirs new vs TMPIMAGE138 census;
`phase-assets135`, `phase-shafix72` gone vs TMPIMAGE138 census;
guard trio + ipa + muperfect unchanged;
`phase-push206` changed 10225 -> 58762 B (still briefed ACTIVE);
ASSETS136 audit ABSENT at probe (logs 3 at probe / 3 at endprobe, scratch PRESENT at scan; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:32:07 -> 06:32:08: no dir new/gone (29 -> 29 excl. own, listdir only);
sibling snapshots unchanged at probe vs endprobe (census log SIBLING ENDPROBE lines).

Disk watch: census-live DF_FREE_LIVE 8008417280 at probe
(census log). TMPIMAGE138 probe token 8010579968, TMPIMAGE137 probe token 8018886656, TMPIMAGE136 probe token 8017780736, TMPIMAGE135 probe token 8023052288, TMPIMAGE134 probe token 8030666752, TMPIMAGE133 probe token 8034557952, TMPIMAGE132 probe token 8042741760, TMPIMAGE131 probe token 8050077696, TMPIMAGE130 probe token 8066498560 carried here in arithmetic.
Arithmetic: 8008417280-8010579968=-2162688
Arithmetic: 8008417280-8018886656=-10469376
Arithmetic: 8008417280-8017780736=-9363456
Arithmetic: 8008417280-8023052288=-14635008
Arithmetic: 8008417280-8030666752=-22249472
Arithmetic: 8008417280-8034557952=-26140672
Arithmetic: 8008417280-8042741760=-34324480
Arithmetic: 8008417280-8050077696=-41660416
Arithmetic: 8008417280-8066498560=-58081280
Live free vs TMPIMAGE138 probe by -2162688 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8008417280 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7730545
- NONZERO_TOTAL_BYTES_DU 1366877569
- ALL_PHASE_DU_TOTAL 1367200400
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8008417280

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-138 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2, and briefed `phase-health142` 0 B).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts (this probe: phase-flash-pit.txt, phase-mcfgint-validate.txt, phase-push42-tree.txt). Own scratch `phase-tmpimage139` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status114/release115/hangsynth106/health142/assets136/photorec21/push206 + own — present as dir at snapshot: 4 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-hangsynth106/health142/assets136/push206 briefed ACTIVE and present; phase-status114/release115/photorec21 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE138

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE138:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE138 census snapshot: `phase-assets135`, `phase-shafix72`.
New at census snapshot scan: `phase-assets136`, `phase-hangsynth106`, `phase-health142`.
Changed: `phase-push206` 10225 -> 58762 (+48537, briefed ACTIVE in both).
Phase dirs excl. own 28 -> 29 (+1; +3 new -2 gone = +1; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7628134 -> 7730545 (+102411; gone nonzero +2769,
new nonzero +56643 (phase-assets136 2747 + phase-hangsynth106 53896),
push206 change +48537,
net +102411).
Arithmetic: 7730545-7628134=102411
Arithmetic: 1366877569-1366775158=102411
Arithmetic: 1367200400-1367097989=102411
Arithmetic: 29-28=1
Arithmetic: 7-6=1
Arithmetic: 22-22=0
Arithmetic: 58762-10225=48537
Arithmetic: 2747+53896=56643
Arithmetic: 56643-2769=53874
Arithmetic: 53874+48537=102411
Arithmetic: 7628134-2769=7625365
Arithmetic: 7625365+56643=7682008
Arithmetic: 7682008+48537=7730545
Arithmetic: 1366775158-2769=1366772389
Arithmetic: 1366772389+56643=1366829032
Arithmetic: 1366829032+48537=1366877569
Arithmetic: 1367097989-2769=1367095220
Arithmetic: 1367095220+56643=1367151863
Arithmetic: 1367151863+48537=1367200400
Arithmetic: 2747+53896+11997+1668659+117808+5816676+58762=7730545
Arithmetic: 2747+53896+430722241+929689528+117808+6232587+58762=1366877569
Arithmetic: 1366877569+322831=1367200400
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 7497332+117808=7615140
Arithmetic: 7615140+10225=7625365
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+10225=1366772389
DU nonzero total 1366775158 -> 1366877569 (+102411). All-phase du
total 1367097989 -> 1367200400 (+102411). Zero count 22 -> 22
(depth≤2; gone zero shafix72 + nonzero assets135, new zero health142 + nonzero assets136/hangsynth106).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS136 audit ABSENT at probe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:32:07. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets136 | 2747 | 2747 | 1 | 2026-12-12T06:31:32+02:00 | 2026-12-12T06:31:32+02:00 | ACTIVE (briefed, 0.010h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.412h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.908h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth106 | 53896 | 53896 | 1 | 2026-12-12T06:31:58+02:00 | 2026-12-12T06:31:58+02:00 | ACTIVE (briefed, 0.002h) |
| tmp/phase-health142 | 0 | 0 | 0 | 2026-12-12T06:32:01+02:00 | 2026-12-12T06:32:01+02:00 | ACTIVE (briefed, ZERO depth≤2) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.822h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.912h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push206 | 58762 | 58762 | 8 | 2026-12-12T06:31:13+02:00 | 2026-12-12T06:31:13+02:00 | ACTIVE (briefed, 0.015h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status114, tmp/phase-release115, tmp/phase-photorec21 no dir at snapshot scan.
Endprobe churn: no dir new/gone 29 -> 29 excl. own (listdir only); sibling snapshots identical probe vs endprobe.
ASSETS136 sibling audit ABSENT at probe (logs 3 at probe / 3 at endprobe, scratch PRESENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
4 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7730545 B; nonzero `du -sb` total
1366877569 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367200400 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.445h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.822h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.588h old); touch newest 2026-12-11T19:50:13+02:00 (10.699h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:32:07+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE138/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T06:32:07+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE138 tokens
(untouched vs TMPIMAGE138); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.908 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.412 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.912 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:32:07+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.908h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 15.412h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.912h remaining). Live depth≤2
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
status114/release115/hangsynth106/health142/assets136/photorec21/push206/tmpimage139 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE138 hours 13.941/15.445/13.945 at
its probe, TMPIMAGE137 hours 13.976/15.481/13.980, TMPIMAGE136 hours 14.009/15.513/14.012 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage139.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7730545,
NONZERO_TOTAL_BYTES_DU 1366877569, ALL_PHASE_DU_TOTAL 1367200400,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.908/15.412/13.912,
prior 13.941/15.445/13.945,
prior 13.976/15.481/13.980,
prior 14.009/15.513/14.012,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status114
tmp/phase-release115 tmp/phase-hangsynth106
tmp/phase-health142 tmp/phase-assets136
tmp/phase-photorec21 tmp/phase-push206
tmp/phase-tmpimage139 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets135
tmp/phase-shafix72,
tmp/stockxbl/xbl.elf,
delta arithmetic 7730545-7628134=102411,
1366877569-1366775158=102411, 1367200400-1367097989=102411,
29-28=1, 7-6=1, 22-22=0,
8008417280, 8010579968, 8018886656, 8017780736, 8023052288, 8030666752, 8034557952, 8042741760, 8050077696, 8066498560,
56643, 53874, 48537, 102411, -2162688, -10469376, -9363456, -14635008, -22249472, -26140672, -34324480, -41660416, -58081280, 10.822, 10.699, 8.588, 11.445,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage139-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage139/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage139-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage139-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage139-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage139-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage139.py`,
`logs/phase-tmpimage139-*.log`.
