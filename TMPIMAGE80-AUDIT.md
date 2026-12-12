# TMPIMAGE80 audit — `tmp/phase-*` census #80 (REPORT ONLY)

Lane TMPIMAGE80. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage80/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage80-*.log`. Harness:
`scripts/test-tmpimage80.py`.

Sources read: `TMPIMAGE79-AUDIT.md` (31 dirs excl. own, 7 nonzero
7659923 B depth≤2 / 1366806947 B du at its snapshot, 24 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.668h /
drivers2 17.172h / pack10 15.671h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS83-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below, logs 0,
scratch ABSENT; carried DF tokens TMPIMAGE79 probe 8350412800,
TMPIMAGE78 probe 8367316992, ASSETS82 start 8361074688, ASSETS82
end 8359256064, TMPIMAGE77 probe 8362643456, ASSETS81 start
8364392448, ASSETS81 end 8364212224),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage80-census.log` (probe
2026-12-12T04:47:52+02:00, cutoff 2026-12-11T04:47:52+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
status75 audit PRESENT 49695 logs 1 scratch PRESENT;
release66 audit PRESENT 30199 logs 5 scratch ABSENT;
assets83 audit ABSENT logs 0 scratch ABSENT;
health93 audit PRESENT 17543 logs 18 scratch ABSENT;
hangsynth66 audit ABSENT logs 5 scratch ABSENT;
pitgate10 audit PRESENT 8626 logs 6 scratch ABSENT;
push169 audit ABSENT logs 0 scratch PRESENT;
tmpimage80 audit ABSENT logs 1 scratch PRESENT;
tmpimage79 audit PRESENT 19193 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status75 phase-release66 phase-assets83
phase-health93 phase-hangsynth66 phase-pitgate10 phase-push169
phase-tmpimage80.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
2 of 7 briefed excl. own (status75 13023 ACTIVE;
push169 87 ACTIVE; release66 no dir at snapshot;
assets83 no dir at snapshot; health93 no dir at snapshot;
hangsynth66 no dir at snapshot; pitgate10 no dir at snapshot;
audits present for status75/release66/health93/pitgate10/tmpimage79,
absent for assets83/hangsynth66/push169/tmpimage80, as above).
Own `phase-tmpimage80` excluded from counts.
Churn TMPIMAGE79 probe (04:46:34) -> this probe (04:47:52):
`phase-assets82` 2868 B dir gone;
`phase-hangrc2` 0 B dir gone;
`phase-hangsynth66` 28892 B dir gone;
`phase-health93` 0 B dir gone;
`phase-release66` 0 B dir gone;
new `phase-push169` 87 B (ACTIVE briefed).
Churn volatile during census minutes — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8348786688 at probe
(census log). TMPIMAGE79 probe token 8350412800, TMPIMAGE78 probe
token 8367316992, ASSETS82 start token 8361074688, ASSETS82 end
token 8359256064, TMPIMAGE77 probe token 8362643456, ASSETS81
start token 8364392448, ASSETS81 end token 8364212224 carried
here in arithmetic (older tokens in TMPIMAGE79).
Arithmetic: 8348786688-8350412800=-1626112
Arithmetic: 8348786688-8367316992=-18530304
Arithmetic: 8348786688-8361074688=-12288000
Arithmetic: 8348786688-8359256064=-10469376
Arithmetic: 8348786688-8362643456=-13856768
Arithmetic: 8348786688-8364392448=-15605760
Arithmetic: 8348786688-8364212224=-15425536
Live free below TMPIMAGE79 probe by 1626112 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8348786688 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 27
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 21
- NONZERO_TOTAL_BYTES_DEPTH2 7628250
- NONZERO_TOTAL_BYTES_DU 1366775274
- ALL_PHASE_DU_TOTAL 1367098105
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-79 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (21; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage80` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status75/release66/assets83/
health93/hangsynth66/pitgate10/push169 + own — present as dir at snapshot: status75 13023,
push169 87);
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
not briefed ACTIVE this lane; assets82/hangrc2/hangsynth66/health93/
release66 gone vs TMPIMAGE79, push169 ACTIVE briefed new).

## Delta vs TMPIMAGE79

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE79:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE79 snapshot: `tmp/phase-assets82` 2868,
`tmp/phase-hangrc2` 0, `tmp/phase-hangsynth66` 28892,
`tmp/phase-health93` 0, `tmp/phase-release66` 0.
New at census snapshot: `phase-push169` 87 (ACTIVE briefed).
Phase dirs excl. own 31 -> 27 (-5 gone +1 new = -4).
Depth≤2 nonzero total 7659923 -> 7628250 (-31673; gone assets82
-2868, gone hangsynth66 -28892, gone hangrc2/health93/release66
-0, new push169 +87, net -31673).
Arithmetic: 2868+28892=31760
Arithmetic: 31760-87=31673
Arithmetic: 87-31760=-31673
Arithmetic: 7628250-7659923=-31673
Arithmetic: 1366775274-1366806947=-31673
Arithmetic: 1367098105-1367129778=-31673
Arithmetic: 27-31=-4
Arithmetic: 6-7=-1
Arithmetic: 21-24=-3
Arithmetic: 11997+1668659+117808+5816676+87+13023=7628250
Arithmetic: 430722241+929689528+117808+6232587+87+13023=1366775274
Arithmetic: 1366775274+322831=1367098105
DU nonzero total 1366806947 -> 1366775274 (-31673). All-phase du
total 1367129778 -> 1367098105 (-31673). Zero count 24 -> 21
(depth≤2; gone zero hangrc2/health93/release66, gone nonzero
assets82/hangsynth66, new nonzero push169).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:47:52. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.150h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.646h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.085h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.650h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push169 | 87 | 87 | 2 | 2026-12-12T04:46:58+02:00 | 2026-12-12T04:46:58+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status75 | 13023 | 13023 | 1 | 2026-12-12T04:46:06+02:00 | 2026-12-12T04:46:06+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 27 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 21 depth≤2; briefed-ACTIVE dirs present
status75/push169 at snapshot).
Nonzero depth≤2 total 7628250 B; nonzero `du -sb` total
1366775274 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367098105 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.085h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(6.850h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:47:52+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE79/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:47:52 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE79 tokens
(untouched vs TMPIMAGE79); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.646 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.150 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.650 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:47:52+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.646h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.150h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.650h). Live depth≤2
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
status75/release66/assets83/health93/hangsynth66/pitgate10/push169/tmpimage80 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE79 hours 15.668/17.172/15.671 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage80.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 27, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 21 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7628250,
NONZERO_TOTAL_BYTES_DU 1366775274, ALL_PHASE_DU_TOTAL 1367098105,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.646/17.150/15.650,
prior 15.668/17.172/15.671,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status75
tmp/phase-release66 tmp/phase-assets83
tmp/phase-health93 tmp/phase-hangsynth66
tmp/phase-pitgate10 tmp/phase-push169
tmp/phase-tmpimage80 tmp/phase-tmpimage79
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-assets82
tmp/phase-hangsynth66 tmp/phase-push169
tmp/stockxbl/xbl.elf,
delta arithmetic 7628250-7659923=-31673,
1366775274-1366806947=-31673, 1367098105-1367129778=-31673,
27-31=-4, 6-7=-1, 21-24=-3,
2868+28892=31760, 31760-87=31673,
8348786688, 8350412800, 8367316992, 8361074688, 8359256064, 8362643456, 8364392448, 8364212224,
49695, 30199, 17543, 8626, 19193, 2868, 28892, 13023, 87, 31673,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage80-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage80/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage80-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage80-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage80-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage80-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage80.py`,
`logs/phase-tmpimage80-*.log`.
