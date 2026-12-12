# TMPIMAGE62 audit — `tmp/phase-*` census #62 (REPORT ONLY)

Lane TMPIMAGE62. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage62/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage62-*.log`. Harness:
`scripts/test-tmpimage62.py`.

Sources read: `TMPIMAGE61-AUDIT.md` (29 dirs excl. own, 5 nonzero
7644693 B depth≤2 / 1366791717 B du at its snapshot, 24 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 16.211h /
drivers2 17.715h / pack10 16.215h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS68-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 14387 B,
logs 8, scratch ABSENT; carried DF tokens from ASSETS68
8465096704 / 8461615104, TMPIMAGE61 probe 8462839808,
TMPIMAGE60 probe 8465141760, TMPIMAGE59 probe 8466755584,
TMPIMAGE58 probe 8473686016, TMPIMAGE57 probe 8487600128,
TMPIMAGE56 probe 8495206400),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage62-census.log` (probe
2026-12-12T04:15:50+02:00, cutoff 2026-12-11T04:15:50+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
status63 audit PRESENT 40567 logs 2 scratch PRESENT;
release54 audit PRESENT 32795 logs 5 scratch ABSENT (done);
hangsynth54 audit ABSENT logs 0 scratch PRESENT;
assets68 audit PRESENT 14387 logs 8 scratch ABSENT (done);
stockready7 audit PRESENT 7851 logs 5 scratch ABSENT (done);
health83 audit ABSENT logs 15 scratch PRESENT;
push154 audit ABSENT logs 0 scratch ABSENT;
tmpimage62 audit ABSENT logs 1 scratch PRESENT;
tmpimage61 audit PRESENT 18753 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status63 phase-release54
phase-hangsynth54 phase-assets68 phase-stockready7
phase-health83 phase-push154 phase-tmpimage62.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
3 of 7 briefed excl. own (status63 7001 ACTIVE,
hangsynth54 zero ACTIVE, health83 zero ACTIVE;
release54/assets68/stockready7/push154 no dir at snapshot;
audits present for status63/release54/assets68/stockready7,
absent for hangsynth54/health83/push154/tmpimage62,
as above).
Own `phase-tmpimage62` excluded from counts.
Churn TMPIMAGE61 probe (04:13:57) -> this probe (04:15:50):
`phase-hangsynth53` 29553 B dir gone,
`phase-health82` 0 B dir gone,
`phase-push153` 0 B dir gone,
`phase-release54` 0 B dir gone at snapshot;
new `phase-assets69` 2335 B (ACTIVE-UNKNOWN, appeared during census),
`phase-hangsynth54` 0 B (ACTIVE briefed, appeared during census),
`phase-health83` 0 B (ACTIVE briefed),
`phase-release55` 0 B (ACTIVE-UNKNOWN, appeared during census),
`phase-status63` 7001 B (ACTIVE briefed).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8456630272 at probe
(census log). TMPIMAGE61 probe token 8462839808, TMPIMAGE60
probe token 8465141760, TMPIMAGE59 probe token 8466755584,
TMPIMAGE58 probe token 8473686016, TMPIMAGE57 probe token
8487600128, ASSETS68 start token 8465096704, ASSETS68 end
token 8461615104 carried here in arithmetic (older tokens above).
Arithmetic: 8456630272-8462839808=-6209536
Arithmetic: 8456630272-8465141760=-8511488
Arithmetic: 8456630272-8465096704=-8466432
Arithmetic: 8456630272-8461615104=-4984832
Arithmetic: 8456630272-8466755584=-10125312
Live free below TMPIMAGE61 probe by 6209536 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8456630272 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7624476
- NONZERO_TOTAL_BYTES_DU 1366771500
- ALL_PHASE_DU_TOTAL 1367094331
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-61 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage62` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status63/release54/hangsynth54/
assets68/stockready7/health83/push154 + own — present as dir
at snapshot: status63 7001 ACTIVE, hangsynth54 zero ACTIVE,
health83 zero ACTIVE);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — now < crossing =
HOLD-not-stale (below), now past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-assets69, phase-release55,
not briefed ACTIVE this lane).

## Delta vs TMPIMAGE61

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE61:
drivers2 newest 2026-12-11T21:56:52+02:00 (`.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE61 snapshot: `tmp/phase-hangsynth53` 29553,
`tmp/phase-health82` 0,
`tmp/phase-push153` 0, `tmp/phase-release54` 0 (dir gone,
audit done).
New at census snapshot: `phase-assets69` 2335 (ACTIVE-UNKNOWN),
`phase-hangsynth54` 0 (ACTIVE briefed),
`phase-health83` 0 (ACTIVE briefed),
`phase-release55` 0 (ACTIVE-UNKNOWN),
`phase-status63` 7001 (ACTIVE briefed);
Phase dirs excl. own 29 -> 30 (+1 net: +5 new -4 gone).
Depth≤2 nonzero total 7644693 -> 7624476 (-20217; new assets69
+2335 + hangsynth54 +0 + health83 +0 + release55 +0 + status63
+7001, gone hangsynth53 -29553 + health82 -0 + push153 -0 +
release54 -0, net -20217).
Arithmetic: 7624476-7644693=-20217
Arithmetic: 1366771500-1366791717=-20217
Arithmetic: 1367094331-1367114548=-20217
Arithmetic: 30-29=1
Arithmetic: 6-5=1
Arithmetic: 24-24=0
Arithmetic: 2335+7001-29553=-20217
Arithmetic: 11997+2335+1668659+117808+5816676+7001=7624476
Arithmetic: 430722241+2335+929689528+117808+6232587+7001=1366771500
Arithmetic: 1366771500+322831=1367094331
DU nonzero total 1366791717 -> 1366771500 (-20217). All-phase du
total 1367114548 -> 1367094331 (-20217). Zero count 24 -> 24
(depth≤2; health82+push153+release54 zero gone, hangsynth54+health83+release55 zero new, hangsynth53 nonzero gone, assets69+status63 nonzero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:15:50. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets69 | 2335 | 2335 | 1 | 2026-12-12T04:15:34+02:00 | 2026-12-12T04:15:34+02:00 | ACTIVE-UNKNOWN (<24h, appeared during census) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.684h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.180h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth54 | 0 | 0 | 0 | 2026-12-12T04:15:35+02:00 | 2026-12-12T04:15:35+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-health83 | 0 | 0 | 0 | 2026-12-12T04:15:05+02:00 | 2026-12-12T04:15:05+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 8.551h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.184h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-release55 | 0 | 0 | 0 | 2026-12-12T04:15:47+02:00 | 2026-12-12T04:15:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status63 | 7001 | 7001 | 1 | 2026-12-12T04:14:01+02:00 | 2026-12-12T04:14:01+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
status63/hangsynth54/health83 at snapshot).
Nonzero depth≤2 total 7624476 B; nonzero `du -sb` total
1366771500 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367094331 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (8.551h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(6.316h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:15:50+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE61/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:15:50 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE61 tokens
(untouched vs TMPIMAGE61); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 16.180 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.684 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.184 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:15:50+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.180h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.684h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.184h). Live depth≤2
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
status63/release54/hangsynth54/assets68/stockready7/health83/
push154/tmpimage62 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE61 hours 16.211/17.715/16.215 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage62.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7624476,
NONZERO_TOTAL_BYTES_DU 1366771500, ALL_PHASE_DU_TOTAL 1367094331,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.180/17.684/16.184,
prior 16.211/17.715/16.215,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status63
tmp/phase-release54 tmp/phase-hangsynth54
tmp/phase-assets68 tmp/phase-stockready7
tmp/phase-health83 tmp/phase-push154 tmp/phase-tmpimage62
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-assets69
tmp/phase-release55 tmp/phase-hangsynth53
tmp/phase-health82 tmp/phase-push153 tmp/phase-tmpimage61
tmp/stockxbl/xbl.elf,
delta arithmetic 7624476-7644693=-20217,
1366771500-1366791717=-20217, 1367094331-1367114548=-20217,
30-29=1, 6-5=1, 24-24=0, 8456630272, 8462839808, 8465141760, 8466755584, 8473686016, 8487600128, 8495206400, 8465096704, 8461615104,
40567, 32795, 14387, 7851, 18753, 2335, 7001, 29553,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage62-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage62/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage62-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage62-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage62-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage62-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage62.py`,
`logs/phase-tmpimage62-*.log`.
