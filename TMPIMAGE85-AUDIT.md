# TMPIMAGE85 audit — `tmp/phase-*` census #85 (REPORT ONLY)

Lane TMPIMAGE85. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage85/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage85-*.log`. Harness:
`scripts/test-tmpimage85.py`.

Sources read: `TMPIMAGE84-AUDIT.md` (31 dirs excl. own, 7 nonzero
7630309 B depth≤2 / 1366777333 B du at its snapshot, 24 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.539h /
drivers2 17.043h / pack10 15.543h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS86-AUDIT.md` PRESENT sibling
snapshot-or-absent (audit 19994, logs 8, scratch ABSENT at census
probe below), `ASSETS87-AUDIT.md` sibling snapshot-or-absent
(ABSENT at census probe below, audit absent, logs 3, scratch
PRESENT; carried tokens from ASSETS86: DF start 8324988928 /
end 8324661248, TMPIMAGE84 probe token 8326676480, TMPIMAGE83
probe token 8327221248, TMPIMAGE82 probe token 8334594048,
ASSETS85 start token 8333631488, TMPIMAGE81 probe token 8339529728,
TMPIMAGE80 probe token 8348786688, TMPIMAGE79 probe token 8350412800,
TMPIMAGE78 probe token 8367316992, ASSETS82 start token 8361074688,
ASSETS82 end token 8359256064, TMPIMAGE77 probe token 8362643456,
ASSETS81 start token 8364392448, ASSETS81 end token 8364212224),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage85-census.log` (probe
2026-12-12T04:55:56+02:00, cutoff 2026-12-11T04:55:56+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status78 audit ABSENT logs 1 scratch PRESENT;
release71 audit ABSENT logs 1 scratch ABSENT;
hangsynth70 audit ABSENT logs 1 scratch PRESENT;
assets86 audit PRESENT 19994 logs 8 scratch ABSENT;
assets87 audit ABSENT logs 3 scratch PRESENT;
stockready11 audit PRESENT 9330 logs 5 scratch ABSENT;
push171 audit ABSENT logs 0 scratch PRESENT;
tmpimage85 audit ABSENT logs 1 scratch PRESENT;
tmpimage84 audit PRESENT 20120 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status78 phase-release71
phase-hangsynth70 phase-assets86 phase-assets87
phase-stockready11 phase-push171 phase-tmpimage85.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
4 of 7 briefed excl. own (status78 0 ZERO ACTIVE briefed;
hangsynth70 41423 ACTIVE briefed; assets87 2616 ACTIVE briefed;
push171 0 ZERO ACTIVE briefed; release71 no dir at snapshot;
assets86 no dir at snapshot; stockready11 no dir at snapshot;
audits present for assets86/stockready11/tmpimage84, absent for
status78/release71/hangsynth70/assets87/push171/tmpimage85, as above).
Own `phase-tmpimage85` excluded from counts.
Churn TMPIMAGE84 probe (04:54:18) -> this probe (04:55:56):
`phase-assets86` 3346 B dir gone;
`phase-hangsynth69` 0 B dir gone;
`phase-release70` 4324 B dir gone;
`phase-shafix62` 0 B dir gone;
`phase-shafix63` 0 B dir gone;
`phase-status77` 7499 B dir gone;
new `phase-assets87` 2616 B (ACTIVE briefed);
new `phase-hangsynth70` 41423 B (ACTIVE briefed);
new `phase-health98` 0 B (ACTIVE-UNKNOWN ZERO);
new `phase-push171` 0 B (ACTIVE briefed ZERO);
new `phase-status78` 0 B (ACTIVE briefed ZERO).
Churn volatile during census minutes — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8316211200 at probe
(census log). TMPIMAGE84 probe token 8326676480, TMPIMAGE83 probe token 8327221248, TMPIMAGE82 probe token 8334594048, ASSETS85 start token 8333631488, TMPIMAGE81 probe token 8339529728, TMPIMAGE80 probe token 8348786688, TMPIMAGE79 probe token 8350412800, TMPIMAGE78 probe token 8367316992, ASSETS82 start token 8361074688, ASSETS82 end token 8359256064, TMPIMAGE77 probe token 8362643456, ASSETS81 start token 8364392448, ASSETS81 end token 8364212224, ASSETS86 start token 8324988928, ASSETS86 end token 8324661248 carried here in arithmetic (older tokens in TMPIMAGE84).
Arithmetic: 8316211200-8326676480=-10465280
Arithmetic: 8316211200-8327221248=-11010048
Arithmetic: 8316211200-8334594048=-18382848
Arithmetic: 8316211200-8333631488=-17420288
Arithmetic: 8316211200-8339529728=-23318528
Arithmetic: 8316211200-8348786688=-32575488
Arithmetic: 8316211200-8350412800=-34201600
Arithmetic: 8316211200-8367316992=-51105792
Arithmetic: 8316211200-8361074688=-44863488
Arithmetic: 8316211200-8359256064=-43044864
Arithmetic: 8316211200-8362643456=-46432256
Arithmetic: 8316211200-8364392448=-48181248
Arithmetic: 8316211200-8364212224=-48001024
Arithmetic: 8316211200-8324988928=-8777728
Arithmetic: 8316211200-8324661248=-8450048
Live free below TMPIMAGE84 probe by 10465280 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8316211200 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7659179
- NONZERO_TOTAL_BYTES_DU 1366806203
- ALL_PHASE_DU_TOTAL 1367129034
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-84 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage85` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status78/release71/hangsynth70/
assets86/assets87/stockready11/push171 + own — present as dir at snapshot: status78 0,
hangsynth70 41423, assets87 2616, push171 0);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-health98,
not briefed ACTIVE this lane; assets86/release70/status77/
hangsynth69/shafix62/shafix63 gone vs TMPIMAGE84,
assets87/hangsynth70/status78/push171 ACTIVE briefed new).

## Delta vs TMPIMAGE84

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE84:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE84 snapshot: `tmp/phase-assets86` 3346,
`tmp/phase-hangsynth69` 0, `tmp/phase-release70` 4324,
`tmp/phase-shafix62` 0, `tmp/phase-shafix63` 0,
`tmp/phase-status77` 7499.
New at census snapshot: `phase-assets87` 2616 (ACTIVE briefed),
`phase-hangsynth70` 41423 (ACTIVE briefed), `phase-health98` 0 (ACTIVE-UNKNOWN ZERO),
`phase-push171` 0 (ACTIVE briefed ZERO), `phase-status78` 0 (ACTIVE briefed ZERO).
Phase dirs excl. own 31 -> 30 (-1; -6 gone +5 new = -1).
Depth≤2 nonzero total 7630309 -> 7659179 (+28870; gone assets86
-3346, gone release70 -4324, gone status77 -7499, new assets87
+2616, new hangsynth70 +41423, net +28870).
Arithmetic: 3346+4324+7499=15169
Arithmetic: 2616+41423=44039
Arithmetic: 44039-15169=28870
Arithmetic: 7659179-7630309=28870
Arithmetic: 1366806203-1366777333=28870
Arithmetic: 1367129034-1367100164=28870
Arithmetic: 30-31=-1
Arithmetic: 6-7=-1
Arithmetic: 24-24=0
Arithmetic: 2616+11997+1668659+41423+117808+5816676=7659179
Arithmetic: 2616+430722241+929689528+41423+117808+6232587=1366806203
Arithmetic: 1366806203+322831=1367129034
DU nonzero total 1366777333 -> 1366806203 (+28870). All-phase du
total 1367100164 -> 1367129034 (+28870). Zero count 24 -> 24
(depth≤2; gone zero hangsynth69/shafix62/shafix63, new zero
health98/push171/status78, gone nonzero assets86/release70/status77,
new nonzero assets87/hangsynth70).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:55:56. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets87 | 2616 | 2616 | 1 | 2026-12-12T04:55:48+02:00 | 2026-12-12T04:55:48+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.016h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.511h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth70 | 41423 | 41423 | 1 | 2026-12-12T04:55:22+02:00 | 2026-12-12T04:55:22+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-health98 | 0 | 0 | 0 | 2026-12-12T04:55:51+02:00 | 2026-12-12T04:55:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.219h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.515h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push171 | 0 | 0 | 0 | 2026-12-12T04:54:28+02:00 | 2026-12-12T04:54:28+02:00 | ZERO (ACTIVE briefed <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status78 | 0 | 0 | 0 | 2026-12-12T04:55:13+02:00 | 2026-12-12T04:55:13+02:00 | ZERO (ACTIVE briefed <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
status78/hangsynth70/assets87/push171 at snapshot).
Nonzero depth≤2 total 7659179 B; nonzero `du -sb` total
1366806203 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367129034 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.219h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(6.985h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:55:56+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE84/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:55:56 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE84 tokens
(untouched vs TMPIMAGE84); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.511 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.016 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.515 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:55:56+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.511h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.016h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.515h). Live depth≤2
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
status78/release71/hangsynth70/assets86/assets87/stockready11/push171/tmpimage85 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE84 hours 15.539/17.043/15.543 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage85.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7659179,
NONZERO_TOTAL_BYTES_DU 1366806203, ALL_PHASE_DU_TOTAL 1367129034,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.511/17.016/15.515,
prior 15.539/17.043/15.543,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status78
tmp/phase-release71 tmp/phase-hangsynth70
tmp/phase-assets86 tmp/phase-assets87
tmp/phase-stockready11 tmp/phase-push171
tmp/phase-tmpimage85 tmp/phase-tmpimage84
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health98 tmp/phase-status77
tmp/phase-hangsynth69 tmp/phase-release70
tmp/phase-shafix62 tmp/phase-shafix63 tmp/stockxbl/xbl.elf,
delta arithmetic 7659179-7630309=28870,
1366806203-1366777333=28870, 1367129034-1367100164=28870,
30-31=-1, 6-7=-1, 24-24=0,
3346+4324+7499=15169, 2616+41423=44039, 44039-15169=28870,
8316211200, 8326676480, 8327221248, 8334594048, 8333631488, 8339529728, 8348786688, 8350412800, 8367316992, 8361074688, 8359256064, 8362643456, 8364392448, 8364212224, 8324988928, 8324661248,
19994, 9330, 20120, 3346, 4324, 7499, 2616, 41423, 15169, 44039, 28870, 9.219, 6.985,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage85-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage85/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage85-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage85-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage85-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage85-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage85.py`,
`logs/phase-tmpimage85-*.log`.
