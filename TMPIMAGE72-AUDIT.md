# TMPIMAGE72 audit — `tmp/phase-*` census #72 (REPORT ONLY)

Lane TMPIMAGE72. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage72/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage72-*.log`. Harness:
`scripts/test-tmpimage72.py`.

Sources read: `TMPIMAGE71-AUDIT.md` (27 dirs excl. own, 5 nonzero
7615853 B depth≤2 / 1366762877 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.883h /
drivers2 17.387h / pack10 15.887h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS77-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below, logs 3,
scratch PRESENT; carried DF tokens from TMPIMAGE71 probe
8397242368, TMPIMAGE70 probe 8404451328, TMPIMAGE69 probe
8403927040, ASSETS76 start 8405172224, ASSETS76 end 8404602880,
ASSETS75 start 8409247744, ASSETS75 end 8408662016, ASSETS74 start
8417214464, ASSETS74 end 8416505856, TMPIMAGE68 probe 8412061696,
ASSETS73 start 8423161856, ASSETS73 end 8421191680),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage72-census.log` (probe
2026-12-12T04:34:35+02:00, cutoff 2026-12-11T04:34:35+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
release61 audit PRESENT 28887 logs 5 scratch ABSENT;
status70 audit ABSENT logs 1 scratch PRESENT;
assets77 audit ABSENT logs 3 scratch PRESENT;
stockready9 audit ABSENT logs 0 scratch ABSENT;
hangsynth61 audit ABSENT logs 1 scratch PRESENT;
shafix58 audit ABSENT logs 2 scratch PRESENT;
push162 audit ABSENT logs 0 scratch PRESENT;
tmpimage72 audit ABSENT logs 1 scratch PRESENT;
tmpimage71 audit PRESENT 18898 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-release61 phase-status70 phase-assets77
phase-stockready9 phase-hangsynth61 phase-shafix58
phase-push162 phase-tmpimage72.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
5 of 7 briefed excl. own (assets77 2972 ACTIVE briefed;
hangsynth61 0 ZERO ACTIVE briefed; push162 46087 ACTIVE briefed;
shafix58 0 ZERO ACTIVE briefed; status70 6586 ACTIVE briefed;
release61/stockready9 no dir at snapshot; audits present for
release61, absent for status70/assets77/stockready9/
hangsynth61/shafix58/push162/tmpimage72, as above).
Own `phase-tmpimage72` excluded from counts.
Churn TMPIMAGE71 probe (04:33:39) -> this probe (04:34:35):
`phase-health89` 0 B dir gone;
`phase-push161` 713 B dir gone;
new `phase-assets77` 2972 B (ACTIVE briefed nonzero);
new `phase-hangsynth61` 0 B (ACTIVE briefed zero);
new `phase-push162` 46087 B (ACTIVE briefed nonzero);
new `phase-shafix58` 0 B (ACTIVE briefed zero);
new `phase-status70` 6586 B (ACTIVE briefed nonzero).

Disk watch: census-live DF_FREE_LIVE 8394588160 at probe
(census log). TMPIMAGE71 probe token 8397242368, TMPIMAGE70 probe
token 8404451328, TMPIMAGE69 probe token 8403927040, TMPIMAGE68
probe token 8412061696, ASSETS76 start token 8405172224, ASSETS76
end token 8404602880, ASSETS75 start token 8409247744, ASSETS75
end token 8408662016, ASSETS74 start token 8417214464, ASSETS74
end token 8416505856, ASSETS73 start token 8423161856, ASSETS73
end token 8421191680 carried here in arithmetic (older tokens
above).
Arithmetic: 8394588160-8397242368=-2654208
Arithmetic: 8394588160-8404451328=-9863168
Arithmetic: 8394588160-8403927040=-9338880
Arithmetic: 8394588160-8412061696=-17473536
Arithmetic: 8394588160-8405172224=-10584064
Arithmetic: 8394588160-8404602880=-10014720
Arithmetic: 8394588160-8409247744=-14659584
Arithmetic: 8394588160-8408662016=-14073856
Arithmetic: 8394588160-8417214464=-22626304
Arithmetic: 8394588160-8416505856=-21917696
Arithmetic: 8394588160-8423161856=-28573696
Arithmetic: 8394588160-8421191680=-26603520
Live free below TMPIMAGE71 probe by 2654208 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8394588160 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7670785
- NONZERO_TOTAL_BYTES_DU 1366817809
- ALL_PHASE_DU_TOTAL 1367140640
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-71 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage72` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (release61/status70/assets77/
stockready9/hangsynth61/shafix58/push162 + own — present as dir
at snapshot: assets77 2972 ACTIVE briefed, hangsynth61 0 ZERO
ACTIVE briefed, push162 46087 ACTIVE briefed, shafix58 0 ZERO
ACTIVE briefed, status70 6586 ACTIVE briefed);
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
not briefed ACTIVE this lane; health89/push161 gone vs
TMPIMAGE71, assets77/hangsynth61/push162/shafix58/status70
ACTIVE briefed).

## Delta vs TMPIMAGE71

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE71:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE71 snapshot: `tmp/phase-health89` 0,
`tmp/phase-push161` 713.
New at census snapshot: `phase-assets77` 2972 (ACTIVE briefed nonzero),
`phase-hangsynth61` 0 (ACTIVE briefed zero),
`phase-push162` 46087 (ACTIVE briefed nonzero),
`phase-shafix58` 0 (ACTIVE briefed zero),
`phase-status70` 6586 (ACTIVE briefed nonzero).
Phase dirs excl. own 27 -> 30 (+3 net: +5 new -2 gone).
Depth≤2 nonzero total 7615853 -> 7670785 (+54932; gone health89
-0, gone push161 -713, new assets77 +2972, new hangsynth61 +0,
new push162 +46087, new shafix58 +0, new status70 +6586,
net +54932).
Arithmetic: 2972+46087+6586=55645
Arithmetic: 55645-713=54932
Arithmetic: 7670785-7615853=54932
Arithmetic: 1366817809-1366762877=54932
Arithmetic: 1367140640-1367085708=54932
Arithmetic: 30-27=3
Arithmetic: 7-5=2
Arithmetic: 23-22=1
Arithmetic: 11997+1668659+117808+5816676+2972+46087+6586=7670785
Arithmetic: 430722241+929689528+117808+6232587+2972+46087+6586=1366817809
Arithmetic: 1366817809+322831=1367140640
DU nonzero total 1366762877 -> 1366817809 (+54932). All-phase du
total 1367085708 -> 1367140640 (+54932). Zero count 22 -> 23
(depth≤2; gone zero health89, gone nonzero push161, new zero
hangsynth61/shafix58, new nonzero assets77/push162/status70).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:34:35. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets77 | 2972 | 2972 | 1 | 2026-12-12T04:34:04+02:00 | 2026-12-12T04:34:04+02:00 | ACTIVE briefed (briefed in-flight, nonzero) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.371h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.867h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth61 | 0 | 0 | 0 | 2026-12-12T04:34:06+02:00 | 2026-12-12T04:34:06+02:00 | ZERO ACTIVE briefed (briefed in-flight, zero) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 8.864h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.871h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push162 | 46087 | 46087 | 2 | 2026-12-12T04:34:06+02:00 | 2026-12-12T04:34:06+02:00 | ACTIVE briefed (briefed in-flight, nonzero) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-shafix58 | 0 | 0 | 0 | 2026-12-12T04:34:08+02:00 | 2026-12-12T04:34:08+02:00 | ZERO ACTIVE briefed (briefed in-flight, zero) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status70 | 6586 | 6586 | 1 | 2026-12-12T04:34:15+02:00 | 2026-12-12T04:34:15+02:00 | ACTIVE briefed (briefed in-flight, nonzero) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
assets77/hangsynth61/push162/shafix58/status70 at snapshot).
Nonzero depth≤2 total 7670785 B; nonzero `du -sb` total
1366817809 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367140640 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (8.864h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(6.629h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:34:35+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE71/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:34:35 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE71 tokens
(untouched vs TMPIMAGE71); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.867 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.371 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.871 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:34:35+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.867h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.371h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.871h). Live depth≤2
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
release61/status70/assets77/stockready9/hangsynth61/shafix58/
push162/tmpimage72 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE71 hours 15.883/17.387/15.887 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage72.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7670785,
NONZERO_TOTAL_BYTES_DU 1366817809, ALL_PHASE_DU_TOTAL 1367140640,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.867/17.371/15.871,
prior 15.883/17.387/15.887,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-release61
tmp/phase-status70 tmp/phase-assets77
tmp/phase-stockready9 tmp/phase-hangsynth61
tmp/phase-shafix58 tmp/phase-push162 tmp/phase-tmpimage72
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-health89
tmp/phase-push161 tmp/phase-tmpimage71
tmp/stockxbl/xbl.elf,
delta arithmetic 7670785-7615853=54932,
1366817809-1366762877=54932, 1367140640-1367085708=54932,
30-27=3, 7-5=2, 23-22=1,
2972+46087+6586=55645, 55645-713=54932,
8394588160, 8397242368, 8404451328, 8403927040, 8412061696, 8417214464, 8416505856, 8423161856, 8421191680, 8409247744, 8408662016, 8405172224, 8404602880,
28887, 18898, 2972, 46087, 6586, 713,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage72-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage72/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage72-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage72-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage72-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage72-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage72.py`,
`logs/phase-tmpimage72-*.log`.
