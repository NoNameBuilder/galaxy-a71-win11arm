# TMPIMAGE87 audit — `tmp/phase-*` census #87 (REPORT ONLY)

Lane TMPIMAGE87. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage87/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage87-*.log`. Harness:
`scripts/test-tmpimage87.py`.

Sources read: `TMPIMAGE86-AUDIT.md` (27 dirs excl. own, 5 nonzero
7621233 B depth≤2 / 1366768257 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.484h /
drivers2 16.988h / pack10 15.488h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS90-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below, logs 1,
scratch PRESENT).
Primary evidence: `logs/phase-tmpimage87-census.log` (probe
2026-12-12T04:58:50+02:00, cutoff 2026-12-11T04:58:50+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status79 audit PRESENT 47997 logs 5 scratch ABSENT;
release72 audit PRESENT 27845 logs 4 scratch ABSENT;
hangsynth71 audit ABSENT logs 1 scratch PRESENT;
health99 audit PRESENT 16171 logs 18 scratch ABSENT;
assets90 audit ABSENT logs 1 scratch PRESENT;
devsess13 audit PRESENT 19317 logs 0 scratch ABSENT;
push172 audit PRESENT 3845 logs 3 scratch ABSENT;
tmpimage87 audit ABSENT logs 1 scratch PRESENT;
tmpimage86 audit PRESENT 20348 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status79 phase-release72
phase-hangsynth71 phase-health99 phase-assets90
phase-devsess13 phase-push172 phase-tmpimage87.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
2 of 7 briefed excl. own (hangsynth71 38672 ACTIVE briefed;
assets90 3692 ACTIVE briefed;
status79 no dir at snapshot; release72 no dir at snapshot;
health99 no dir at snapshot; devsess13 no dir at snapshot;
push172 no dir at snapshot;
audits present for status79/release72/health99/devsess13/push172/tmpimage86, absent for
hangsynth71/assets90/tmpimage87, as above).
Own `phase-tmpimage87` excluded from counts.
Churn TMPIMAGE86 probe (04:57:36) -> this probe (04:58:50):
`phase-status79` 6093 B dir gone;
`phase-health99` 0 B dir gone;
new `phase-assets90` 3692 B (ACTIVE briefed);
new `phase-hangsynth71` 38672 B (ACTIVE briefed).
Churn volatile during census minutes — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8302305280 at probe
(census log). TMPIMAGE86 probe token 8309407744, TMPIMAGE85 probe token 8316211200, TMPIMAGE84 probe token 8326676480, TMPIMAGE83 probe token 8327221248, TMPIMAGE82 probe token 8334594048, ASSETS85 start token 8333631488, TMPIMAGE81 probe token 8339529728, TMPIMAGE80 probe token 8348786688, TMPIMAGE79 probe token 8350412800, TMPIMAGE78 probe token 8367316992, ASSETS82 start token 8361074688, ASSETS82 end token 8359256064, TMPIMAGE77 probe token 8362643456, ASSETS81 start token 8364392448, ASSETS81 end token 8364212224, ASSETS86 start token 8324988928, ASSETS86 end token 8324661248, ASSETS87 start token 8316583936, ASSETS87 end token 8316366848, ASSETS88 start token 8318758912, ASSETS88 end token 8316108800 carried here in arithmetic (older tokens in TMPIMAGE86).
Arithmetic: 8302305280-8309407744=-7102464
Arithmetic: 8302305280-8316211200=-13905920
Arithmetic: 8302305280-8326676480=-24371200
Arithmetic: 8302305280-8327221248=-24915968
Arithmetic: 8302305280-8334594048=-32288768
Arithmetic: 8302305280-8333631488=-31326208
Arithmetic: 8302305280-8339529728=-37224448
Arithmetic: 8302305280-8348786688=-46481408
Arithmetic: 8302305280-8350412800=-48107520
Arithmetic: 8302305280-8367316992=-65011712
Arithmetic: 8302305280-8361074688=-58769408
Arithmetic: 8302305280-8359256064=-56950784
Arithmetic: 8302305280-8362643456=-60338176
Arithmetic: 8302305280-8364392448=-62087168
Arithmetic: 8302305280-8364212224=-61906944
Arithmetic: 8302305280-8324988928=-22683648
Arithmetic: 8302305280-8324661248=-22355968
Arithmetic: 8302305280-8316583936=-14278656
Arithmetic: 8302305280-8316366848=-14061568
Arithmetic: 8302305280-8318758912=-16453632
Arithmetic: 8302305280-8316108800=-13803520
Live free below TMPIMAGE86 probe by 7102464 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8302305280 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 27
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 21
- NONZERO_TOTAL_BYTES_DEPTH2 7657504
- NONZERO_TOTAL_BYTES_DU 1366804528
- ALL_PHASE_DU_TOTAL 1367127359
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-86 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (21; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage87` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status79/release72/hangsynth71/health99/assets90/devsess13/push172 + own — present as dir at snapshot: hangsynth71 38672, assets90 3692);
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
not briefed ACTIVE this lane; status79/health99
gone vs TMPIMAGE86, assets90/hangsynth71 new).

## Delta vs TMPIMAGE86

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE86:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE86 snapshot: `tmp/phase-status79` 6093,
`tmp/phase-health99` 0.
New at census snapshot: `phase-assets90` 3692 (ACTIVE briefed),
`phase-hangsynth71` 38672 (ACTIVE briefed).
Phase dirs excl. own 27 -> 27 (+0; -2 gone +2 new = +0).
Depth≤2 nonzero total 7621233 -> 7657504 (+36271; gone status79
-6093, new assets90
+3692, new hangsynth71 +38672, net +36271).
Arithmetic: 3692+38672=42364
Arithmetic: 42364-6093=36271
Arithmetic: 7657504-7621233=36271
Arithmetic: 1366804528-1366768257=36271
Arithmetic: 1367127359-1367091088=36271
Arithmetic: 27-27=0
Arithmetic: 6-5=1
Arithmetic: 21-22=-1
Arithmetic: 3692+11997+1668659+38672+117808+5816676=7657504
Arithmetic: 3692+430722241+929689528+38672+117808+6232587=1366804528
Arithmetic: 1366804528+322831=1367127359
DU nonzero total 1366768257 -> 1366804528 (+36271). All-phase du
total 1367091088 -> 1367127359 (+36271). Zero count 22 -> 21
(depth≤2; gone zero health99, gone nonzero status79,
new nonzero assets90/hangsynth71).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:58:50. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets90 | 3692 | 3692 | 1 | 2026-12-12T04:58:48+02:00 | 2026-12-12T04:58:48+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.967h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.463h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth71 | 38672 | 38672 | 1 | 2026-12-12T04:58:18+02:00 | 2026-12-12T04:58:49+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.268h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.467h remaining) |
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
hangsynth71/assets90 at snapshot).
Nonzero depth≤2 total 7657504 B; nonzero `du -sb` total
1366804528 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367127359 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.268h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.033h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:58:50+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE86/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:58:50 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE86 tokens
(untouched vs TMPIMAGE86); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.463 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.967 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.467 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:58:50+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.463h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.967h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.467h). Live depth≤2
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
status79/release72/hangsynth71/health99/assets90/devsess13/push172/tmpimage87 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE86 hours 15.484/16.988/15.488 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage87.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 27, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 21 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7657504,
NONZERO_TOTAL_BYTES_DU 1366804528, ALL_PHASE_DU_TOTAL 1367127359,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.463/16.967/15.467,
prior 15.484/16.988/15.488,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status79
tmp/phase-release72 tmp/phase-hangsynth71
tmp/phase-health99 tmp/phase-assets90
tmp/phase-devsess13 tmp/phase-push172
tmp/phase-tmpimage87 tmp/phase-tmpimage86
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-status79 tmp/phase-health99
tmp/stockxbl/xbl.elf,
delta arithmetic 7657504-7621233=36271,
1366804528-1366768257=36271, 1367127359-1367091088=36271,
27-27=0, 6-5=1, 21-22=-1,
3692+38672=42364, 42364-6093=36271,
8302305280, 8309407744, 8316211200, 8326676480, 8327221248, 8334594048, 8333631488, 8339529728, 8348786688, 8350412800, 8367316992, 8361074688, 8359256064, 8362643456, 8364392448, 8364212224, 8324988928, 8324661248, 8316583936, 8316366848, 8318758912, 8316108800,
47997, 27845, 16171, 19317, 3845, 20348, 3692, 38672, 42364, 36271, 9.268, 7.033,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage87-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage87/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage87-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage87-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage87-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage87-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage87.py`,
`logs/phase-tmpimage87-*.log`.
