# TMPIMAGE73 audit — `tmp/phase-*` census #73 (REPORT ONLY)

Lane TMPIMAGE73. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage73/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage73-*.log`. Harness:
`scripts/test-tmpimage73.py`.

Sources read: `TMPIMAGE72-AUDIT.md` (30 dirs excl. own, 7 nonzero
7670785 B depth≤2 / 1366817809 B du at its snapshot, 23 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.867h /
drivers2 17.371h / pack10 15.871h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS78-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below, logs 3,
scratch PRESENT; carried DF tokens from TMPIMAGE72 probe
8394588160, TMPIMAGE71 probe 8397242368, TMPIMAGE70 probe
8404451328, TMPIMAGE69 probe 8403927040, ASSETS76 start 8405172224,
ASSETS76 end 8404602880, ASSETS75 start 8409247744, ASSETS75 end
8408662016, ASSETS74 start 8417214464, ASSETS74 end 8416505856,
TMPIMAGE68 probe 8412061696, ASSETS73 start 8423161856, ASSETS73
end 8421191680),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage73-census.log` (probe
2026-12-12T04:36:10+02:00, cutoff 2026-12-11T04:36:10+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
status70 audit PRESENT 51107 logs 2 scratch PRESENT;
release62 audit PRESENT 29037 logs 0 scratch ABSENT;
assets78 audit ABSENT logs 3 scratch PRESENT;
stocksess10 audit PRESENT 10938 logs 3 scratch ABSENT;
hangrc1 audit PRESENT 2687 logs 5 scratch ABSENT;
hangsynth62 audit ABSENT logs 1 scratch ABSENT;
push162 audit PRESENT 4101 logs 3 scratch ABSENT;
tmpimage73 audit ABSENT logs 1 scratch PRESENT;
tmpimage72 audit PRESENT 19641 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status70 phase-release62 phase-assets78
phase-stocksess10 phase-hangrc1 phase-hangsynth62 phase-push162
phase-tmpimage73.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
2 of 7 briefed excl. own (assets78 2957 ACTIVE briefed;
status70 6586 ACTIVE briefed;
release62/stocksess10/hangrc1/hangsynth62/push162 no dir at
snapshot; audits present for status70/release62/stocksess10/
hangrc1/push162, absent for assets78/hangsynth62/tmpimage73,
as above).
Own `phase-tmpimage73` excluded from counts.
Churn TMPIMAGE72 probe (04:34:35) -> this probe (04:36:10):
`phase-assets77` 2972 B dir gone;
`phase-hangsynth61` 0 B dir gone;
`phase-shafix58` 0 B dir gone;
`phase-push162` 46087 B dir gone;
new `phase-assets78` 2957 B (ACTIVE briefed nonzero);
new `phase-pitgate9` 0 B (ACTIVE-UNKNOWN zero, not briefed).

Disk watch: census-live DF_FREE_LIVE 8388829184 at probe
(census log). TMPIMAGE72 probe token 8394588160, TMPIMAGE71 probe
token 8397242368, TMPIMAGE70 probe token 8404451328, TMPIMAGE69
probe token 8403927040, TMPIMAGE68 probe token 8412061696,
ASSETS76 start token 8405172224, ASSETS76 end token 8404602880,
ASSETS75 start token 8409247744, ASSETS75 end token 8408662016,
ASSETS74 start token 8417214464, ASSETS74 end token 8416505856,
ASSETS73 start token 8423161856, ASSETS73 end token 8421191680
carried here in arithmetic (older tokens above).
Arithmetic: 8388829184-8394588160=-5758976
Arithmetic: 8388829184-8397242368=-8413184
Arithmetic: 8388829184-8404451328=-15622144
Arithmetic: 8388829184-8403927040=-15097856
Arithmetic: 8388829184-8412061696=-23232512
Arithmetic: 8388829184-8405172224=-16343040
Arithmetic: 8388829184-8404602880=-15773696
Arithmetic: 8388829184-8409247744=-20418560
Arithmetic: 8388829184-8408662016=-19832832
Arithmetic: 8388829184-8417214464=-28385280
Arithmetic: 8388829184-8416505856=-27676672
Arithmetic: 8388829184-8423161856=-34332672
Arithmetic: 8388829184-8421191680=-32362496
Live free below TMPIMAGE72 probe by 5758976 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8388829184 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7624683
- NONZERO_TOTAL_BYTES_DU 1366771707
- ALL_PHASE_DU_TOTAL 1367094538
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-72 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage73` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status70/release62/assets78/
stocksess10/hangrc1/hangsynth62/push162 + own — present as dir
at snapshot: assets78 2957 ACTIVE briefed, status70 6586
ACTIVE briefed);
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
not briefed ACTIVE this lane; assets77/hangsynth61/shafix58/
push162 gone vs TMPIMAGE72, assets78 ACTIVE briefed,
status70 ACTIVE briefed, pitgate9 new ACTIVE-UNKNOWN).

## Delta vs TMPIMAGE72

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE72:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE72 snapshot: `tmp/phase-assets77` 2972,
`tmp/phase-hangsynth61` 0, `tmp/phase-shafix58` 0,
`tmp/phase-push162` 46087.
New at census snapshot: `phase-assets78` 2957 (ACTIVE briefed nonzero),
`phase-pitgate9` 0 (ACTIVE-UNKNOWN zero).
Phase dirs excl. own 30 -> 28 (-2 net: +2 new -4 gone).
Depth≤2 nonzero total 7670785 -> 7624683 (-46102; gone assets77
-2972, gone hangsynth61 -0, gone shafix58 -0, gone push162 -46087,
new assets78 +2957, new pitgate9 +0, net -46102).
Arithmetic: 2972+46087=49059
Arithmetic: 49059-2957=46102
Arithmetic: 7624683-7670785=-46102
Arithmetic: 1366771707-1366817809=-46102
Arithmetic: 1367094538-1367140640=-46102
Arithmetic: 28-30=-2
Arithmetic: 6-7=-1
Arithmetic: 22-23=-1
Arithmetic: 2957+11997+1668659+117808+5816676+6586=7624683
Arithmetic: 2957+430722241+929689528+117808+6232587+6586=1366771707
Arithmetic: 1366771707+322831=1367094538
DU nonzero total 1366817809 -> 1366771707 (-46102). All-phase du
total 1367140640 -> 1367094538 (-46102). Zero count 23 -> 22
(depth≤2; gone zero hangsynth61/shafix58, gone nonzero
assets77/push162, new zero pitgate9, new nonzero assets78).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:36:10. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets78 | 2957 | 2957 | 1 | 2026-12-12T04:35:56+02:00 | 2026-12-12T04:35:56+02:00 | ACTIVE briefed (briefed in-flight, nonzero) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.345h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.841h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 8.890h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.845h remaining) |
| tmp/phase-pitgate9 | 0 | 0 | 0 | 2026-12-12T04:36:08+02:00 | 2026-12-12T04:36:08+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status70 | 6586 | 6586 | 1 | 2026-12-12T04:34:15+02:00 | 2026-12-12T04:34:15+02:00 | ACTIVE briefed (briefed in-flight, nonzero) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
assets78/status70 at snapshot).
Nonzero depth≤2 total 7624683 B; nonzero `du -sb` total
1366771707 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367094538 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (8.890h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(6.655h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:36:10+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE72/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:36:10 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE72 tokens
(untouched vs TMPIMAGE72); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.841 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.345 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.845 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:36:10+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.841h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.345h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.845h). Live depth≤2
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
status70/release62/assets78/stocksess10/hangrc1/hangsynth62/
push162/tmpimage73 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE72 hours 15.867/17.371/15.871 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage73.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7624683,
NONZERO_TOTAL_BYTES_DU 1366771707, ALL_PHASE_DU_TOTAL 1367094538,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.841/17.345/15.845,
prior 15.867/17.371/15.871,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status70
tmp/phase-release62 tmp/phase-assets78
tmp/phase-stocksess10 tmp/phase-hangrc1
tmp/phase-hangsynth62 tmp/phase-push162 tmp/phase-tmpimage73
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-assets77
tmp/phase-hangsynth61 tmp/phase-shafix58 tmp/phase-push162
tmp/phase-pitgate9 tmp/phase-tmpimage72
tmp/stockxbl/xbl.elf,
delta arithmetic 7624683-7670785=-46102,
1366771707-1366817809=-46102, 1367094538-1367140640=-46102,
28-30=-2, 6-7=-1, 22-23=-1,
2972+46087=49059, 49059-2957=46102,
8388829184, 8394588160, 8397242368, 8404451328, 8403927040, 8412061696, 8417214464, 8416505856, 8423161856, 8421191680, 8409247744, 8408662016, 8405172224, 8404602880,
51107, 29037, 10938, 2687, 4101, 19641, 2957, 46087, 6586, 2972,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage73-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage73/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage73-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage73-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage73-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage73-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage73.py`,
`logs/phase-tmpimage73-*.log`.
