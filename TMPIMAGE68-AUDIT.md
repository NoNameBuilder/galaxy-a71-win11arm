# TMPIMAGE68 audit — `tmp/phase-*` census #68 (REPORT ONLY)

Lane TMPIMAGE68. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage68/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage68-*.log`. Harness:
`scripts/test-tmpimage68.py`.

Sources read: `TMPIMAGE67-AUDIT.md` (27 dirs excl. own, 5 nonzero
7616611 B depth≤2 / 1366763635 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 16.024h /
drivers2 17.528h / pack10 16.028h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS74-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 19417 B,
logs 3, scratch PRESENT; carried DF tokens from ASSETS74
start 8417214464, ASSETS74 end 8416505856, TMPIMAGE67 probe
8421810176, TMPIMAGE66 probe 8427536384, ASSETS73 start
8423161856, ASSETS73 end 8421191680, TMPIMAGE65 probe 8427184128,
TMPIMAGE64 probe 8442720256, TMPIMAGE63 probe 8446853120,
TMPIMAGE62 probe 8456630272, TMPIMAGE61 probe 8462839808,
TMPIMAGE60 probe 8465141760, ASSETS72 start token 8426840064),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage68-census.log` (probe
2026-12-12T04:27:11+02:00, cutoff 2026-12-11T04:27:11+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
status67 audit PRESENT 45083 logs 0 scratch ABSENT (done);
release59 audit ABSENT logs 0 scratch ABSENT;
hangsynth58 audit ABSENT logs 5 scratch ABSENT;
assets74 audit PRESENT 19417 logs 3 scratch PRESENT;
health87 audit ABSENT logs 15 scratch PRESENT;
push159 audit ABSENT logs 3 scratch ABSENT;
stocksess9 audit ABSENT logs 0 scratch ABSENT;
tmpimage68 audit ABSENT logs 1 scratch PRESENT;
tmpimage67 audit PRESENT 18248 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-assets74 phase-hangsynth58 phase-health87
phase-push159 phase-release59 phase-status67 phase-stocksess9
phase-tmpimage68.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
3 of 7 briefed excl. own (assets74 2836 ACTIVE nonzero;
health87 356 ACTIVE nonzero;
status67/release59/hangsynth58/push159/stocksess9 no dir
at snapshot; audits present for status67/assets74, absent
for release59/hangsynth58/health87/push159/stocksess9/tmpimage68,
as above).
Own `phase-tmpimage68` excluded from counts.
Churn TMPIMAGE67 probe (04:25:11) -> this probe (04:27:11):
`phase-health86` 1471 B dir gone, `phase-release58` 0 B dir gone;
new `phase-assets74` 2836 B (ACTIVE briefed),
new `phase-health87` 356 B (ACTIVE briefed).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8412061696 at probe
(census log). ASSETS74 start token 8417214464, ASSETS74 end
token 8416505856, TMPIMAGE67 probe token 8421810176,
TMPIMAGE66 probe token 8427536384, ASSETS73 start token
8423161856, ASSETS73 end token 8421191680, TMPIMAGE65 probe
token 8427184128, TMPIMAGE64 probe token 8442720256, TMPIMAGE63
probe token 8446853120, TMPIMAGE62 probe token 8456630272,
TMPIMAGE61 probe token 8462839808, TMPIMAGE60 probe token
8465141760, ASSETS72 start token 8426840064 carried here
in arithmetic (older tokens above).
Arithmetic: 8412061696-8417214464=-5152768
Arithmetic: 8412061696-8416505856=-4444160
Arithmetic: 8412061696-8421810176=-9748480
Arithmetic: 8412061696-8427536384=-15474688
Arithmetic: 8412061696-8423161856=-11100160
Arithmetic: 8412061696-8421191680=-9129984
Arithmetic: 8412061696-8427184128=-15122432
Arithmetic: 8412061696-8442720256=-30658560
Arithmetic: 8412061696-8446853120=-34791424
Arithmetic: 8412061696-8456630272=-44568576
Arithmetic: 8412061696-8462839808=-50778112
Arithmetic: 8412061696-8465141760=-53080064
Arithmetic: 8412061696-8426840064=-14778368
Live free below TMPIMAGE67 probe by 9748480 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8412061696 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 27
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 21
- NONZERO_TOTAL_BYTES_DEPTH2 7618332
- NONZERO_TOTAL_BYTES_DU 1366765356
- ALL_PHASE_DU_TOTAL 1367088187
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-67 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (21; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage68` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status67/release59/hangsynth58/
assets74/health87/push159/stocksess9 + own — present as dir
at snapshot: assets74 2836 ACTIVE nonzero,
health87 356 ACTIVE nonzero);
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
not briefed ACTIVE this lane; health86/release58 gone vs
TMPIMAGE67, assets74/health87 ACTIVE briefed).

## Delta vs TMPIMAGE67

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE67:
drivers2 newest 2026-12-11T21:56:52+02:00 (`.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE67 snapshot: `tmp/phase-health86` 1471,
`tmp/phase-release58` 0.
New at census snapshot: `phase-assets74` 2836 (ACTIVE briefed),
`phase-health87` 356 (ACTIVE briefed).
Phase dirs excl. own 27 -> 27 (0 net: +2 new -2 gone).
Depth≤2 nonzero total 7616611 -> 7618332 (+1721; new assets74
+2836, new health87 +356, gone health86 -1471, gone release58
+0, net +1721).
Arithmetic: 7618332-7616611=1721
Arithmetic: 1366765356-1366763635=1721
Arithmetic: 1367088187-1367086466=1721
Arithmetic: 27-27=0
Arithmetic: 6-5=1
Arithmetic: 21-22=-1
Arithmetic: 2836+356-1471=1721
Arithmetic: 11997+2836+1668659+356+117808+5816676=7618332
Arithmetic: 430722241+2836+929689528+356+117808+6232587=1366765356
Arithmetic: 1366765356+322831=1367088187
DU nonzero total 1366763635 -> 1366765356 (+1721). All-phase du
total 1367086466 -> 1367088187 (+1721). Zero count 22 -> 21
(depth≤2; health86 nonzero gone, release58 zero gone, assets74
+ health87 nonzero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:27:11. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets74 | 2836 | 2836 | 1 | 2026-12-12T04:25:53+02:00 | 2026-12-12T04:25:53+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.495h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.990h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health87 | 356 | 356 | 1 | 2026-12-12T04:26:50+02:00 | 2026-12-12T04:26:50+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 8.740h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.994h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 27 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 21 depth≤2; briefed-ACTIVE dirs present
assets74/health87 at snapshot).
Nonzero depth≤2 total 7618332 B; nonzero `du -sb` total
1366765356 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367088187 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (8.740h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(6.505h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:27:11+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE67/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:27:11 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE67 tokens
(untouched vs TMPIMAGE67); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.990 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.495 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.994 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:27:11+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.990h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.495h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.994h). Live depth≤2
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
status67/release59/hangsynth58/assets74/health87/push159/
stocksess9/tmpimage68 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE67 hours 16.024/17.528/16.028 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage68.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 27, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 21 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7618332,
NONZERO_TOTAL_BYTES_DU 1366765356, ALL_PHASE_DU_TOTAL 1367088187,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.990/17.495/15.994,
prior 16.024/17.528/16.028,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status67
tmp/phase-release59 tmp/phase-hangsynth58
tmp/phase-assets74 tmp/phase-health87 tmp/phase-push159
tmp/phase-stocksess9 tmp/phase-tmpimage68
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-health86
tmp/phase-release58 tmp/phase-tmpimage67
tmp/stockxbl/xbl.elf,
delta arithmetic 7618332-7616611=1721,
1366765356-1366763635=1721, 1367088187-1367086466=1721,
27-27=0, 6-5=1, 21-22=-1,
8412061696, 8417214464, 8416505856, 8421810176, 8427536384, 8423161856, 8421191680, 8426840064,
45083, 19417, 18248, 2836, 356, 1471,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage68-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage68/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage68-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage68-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage68-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage68-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage68.py`,
`logs/phase-tmpimage68-*.log`.
