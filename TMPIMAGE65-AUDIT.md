# TMPIMAGE65 audit — `tmp/phase-*` census #65 (REPORT ONLY)

Lane TMPIMAGE65. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage65/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage65-*.log`. Harness:
`scripts/test-tmpimage65.py`.

Sources read: `TMPIMAGE64-AUDIT.md` (28 dirs excl. own, 6 nonzero
7634680 B depth≤2 / 1366781704 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 16.115h /
drivers2 17.619h / pack10 16.119h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS71-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 17259 B,
logs 8, scratch ABSENT (done); carried DF tokens from TMPIMAGE64 probe
8442720256, TMPIMAGE63 probe 8446853120, TMPIMAGE62 probe
8456630272, TMPIMAGE61 probe 8462839808, TMPIMAGE60 probe
8465141760, ASSETS68 start token
8465096704, ASSETS68 end token 8461615104, TMPIMAGE59 probe
8466755584, TMPIMAGE58 probe 8473686016, TMPIMAGE57 probe
8487600128, TMPIMAGE56 probe 8495206400),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage65-census.log` (probe
2026-12-12T04:21:59+02:00, cutoff 2026-12-11T04:21:59+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
assets71 audit PRESENT 17259 logs 8 scratch ABSENT (done);
status65 audit ABSENT logs 1 scratch ABSENT;
hangsynth56 audit ABSENT logs 2 scratch PRESENT;
outcomerc4 audit PRESENT 6084 logs 5 scratch ABSENT (done);
health84 audit PRESENT 15854 logs 17 scratch PRESENT;
release57 audit ABSENT logs 0 scratch PRESENT;
push156 audit PRESENT 3799 logs 3 scratch ABSENT (done);
tmpimage65 audit ABSENT logs 1 scratch PRESENT;
tmpimage64 audit PRESENT 18275 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-assets71 phase-status65 phase-hangsynth56
phase-outcomerc4 phase-health84 phase-release57 phase-push156
phase-tmpimage65.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
3 of 7 briefed excl. own (hangsynth56 0 ACTIVE ZERO,
health84 17537 ACTIVE, release57 5137 ACTIVE;
assets71/status65/outcomerc4/push156 no dir
at snapshot; audits present for assets71/outcomerc4/health84/
push156, absent for status65/hangsynth56/release57/tmpimage65,
as above).
Own `phase-tmpimage65` excluded from counts.
Churn TMPIMAGE64 probe (04:19:44) -> this probe (04:21:59):
`phase-assets71` 2232 B dir gone,
`phase-hangsynth55` 0 B dir gone,
`phase-release56` 17308 B dir gone;
new `phase-assets72` 0 B (not briefed),
`phase-hangsynth56` 0 B (ACTIVE briefed),
`phase-health84` 17537 B (ACTIVE briefed),
`phase-photorec7` 0 B (not briefed),
`phase-release57` 5137 B (ACTIVE briefed).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8427184128 at probe
(census log). TMPIMAGE64 probe token 8442720256, TMPIMAGE63
probe token 8446853120, TMPIMAGE62
probe token 8456630272, TMPIMAGE61
probe token 8462839808, TMPIMAGE60 probe token 8465141760,
TMPIMAGE59 probe token
8466755584, TMPIMAGE58 probe token
8473686016, TMPIMAGE57 probe token 8487600128, ASSETS68 start
token 8465096704, ASSETS68 end token 8461615104 carried here
in arithmetic (older tokens above).
Arithmetic: 8427184128-8442720256=-15536128
Arithmetic: 8427184128-8446853120=-19668992
Arithmetic: 8427184128-8456630272=-29446144
Arithmetic: 8427184128-8462839808=-35655680
Arithmetic: 8427184128-8465141760=-37957632
Arithmetic: 8427184128-8465096704=-37912576
Arithmetic: 8427184128-8461615104=-34430976
Arithmetic: 8427184128-8466755584=-39571456
Live free below TMPIMAGE64 probe by 15536128 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8427184128 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7637814
- NONZERO_TOTAL_BYTES_DU 1366784838
- ALL_PHASE_DU_TOTAL 1367107669
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-64 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage65` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (assets71/status65/hangsynth56/
outcomerc4/health84/release57/push156 + own — present as dir
at snapshot: hangsynth56 0 ACTIVE ZERO, health84 17537 ACTIVE,
release57 5137 ACTIVE);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-assets72, phase-photorec7,
not briefed ACTIVE this lane).

## Delta vs TMPIMAGE64

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE64:
drivers2 newest 2026-12-11T21:56:52+02:00 (`.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE64 snapshot: `tmp/phase-assets71` 2232,
`tmp/phase-hangsynth55` 0, `tmp/phase-release56` 17308.
New at census snapshot: `phase-assets72` 0 (not briefed),
`phase-hangsynth56` 0 (ACTIVE briefed),
`phase-health84` 17537 (ACTIVE briefed),
`phase-photorec7` 0 (not briefed),
`phase-release57` 5137 (ACTIVE briefed);
Phase dirs excl. own 28 -> 30 (+2 net: +5 new -3 gone).
Depth≤2 nonzero total 7634680 -> 7637814 (+3134; new health84
+17537, release57 +5137, hangsynth56 +0, assets72 +0,
photorec7 +0, gone assets71 -2232, hangsynth55 -0,
release56 -17308, net +3134).
Arithmetic: 7637814-7634680=3134
Arithmetic: 1366784838-1366781704=3134
Arithmetic: 1367107669-1367104535=3134
Arithmetic: 30-28=2
Arithmetic: 6-6=0
Arithmetic: 24-22=2
Arithmetic: 17537+5137-2232-17308=3134
Arithmetic: 11997+1668659+17537+117808+5816676+5137=7637814
Arithmetic: 430722241+929689528+17537+117808+6232587+5137=1366784838
Arithmetic: 1366784838+322831=1367107669
DU nonzero total 1366781704 -> 1366784838 (+3134). All-phase du
total 1367104535 -> 1367107669 (+3134). Zero count 22 -> 24
(depth≤2; assets72+photorec7+hangsynth56 zero new, hangsynth55
zero gone, assets71+release56 nonzero gone,
health84+release57 nonzero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:21:59. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets72 | 0 | 0 | 0 | 2026-12-12T04:21:57+02:00 | 2026-12-12T04:21:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, new not briefed) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.581h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.077h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth56 | 0 | 0 | 0 | 2026-12-12T04:20:18+02:00 | 2026-12-12T04:20:18+02:00 | ACTIVE ZERO (briefed in-flight) |
| tmp/phase-health84 | 17537 | 17537 | 2 | 2026-12-12T04:21:59+02:00 | 2026-12-12T04:21:59+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 8.653h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.081h remaining) |
| tmp/phase-photorec7 | 0 | 0 | 0 | 2026-12-12T04:21:57+02:00 | 2026-12-12T04:21:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, new not briefed) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-release57 | 5137 | 5137 | 1 | 2026-12-12T04:21:57+02:00 | 2026-12-12T04:21:57+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
hangsynth56/health84/release57 at snapshot).
Nonzero depth≤2 total 7637814 B; nonzero `du -sb` total
1366784838 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367107669 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (8.653h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(6.419h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:21:59+02:00. All `du -sb` rc0, no
timeout/partial (DU_PARTIALS []).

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

Carried from TMPIMAGE64/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:21:59 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE64 tokens
(untouched vs TMPIMAGE64); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 16.077 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.581 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.081 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:21:59+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.077h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.581h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.081h). Live depth≤2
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
assets71/status65/hangsynth56/outcomerc4/health84/release57/
push156/tmpimage65 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE64 hours 16.115/17.619/16.119 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage65.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7637814,
NONZERO_TOTAL_BYTES_DU 1366784838, ALL_PHASE_DU_TOTAL 1367107669,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.077/17.581/16.081,
prior 16.115/17.619/16.119,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-assets71
tmp/phase-status65 tmp/phase-hangsynth56
tmp/phase-outcomerc4 tmp/phase-health84
tmp/phase-release57 tmp/phase-push156 tmp/phase-tmpimage65
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-assets72
tmp/phase-photorec7 tmp/phase-release56
tmp/phase-tmpimage64
tmp/stockxbl/xbl.elf,
delta arithmetic 7637814-7634680=3134,
1366784838-1366781704=3134, 1367107669-1367104535=3134,
30-28=2, 6-6=0, 24-22=2,
8427184128, 8442720256, 8446853120, 8456630272, 8462839808, 8465141760, 8466755584, 8473686016, 8487600128, 8495206400, 8465096704, 8461615104,
17259, 6084, 15854, 3799, 18275, 17537, 5137, 2232, 17308,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage65-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage65/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage65-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage65-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage65-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage65-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage65.py`,
`logs/phase-tmpimage65-*.log`.
