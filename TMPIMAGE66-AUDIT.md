# TMPIMAGE66 audit — `tmp/phase-*` census #66 (REPORT ONLY)

Lane TMPIMAGE66. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage66/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage66-*.log`. Harness:
`scripts/test-tmpimage66.py`.

Sources read: `TMPIMAGE65-AUDIT.md` (30 dirs excl. own, 6 nonzero
7637814 B depth≤2 / 1366784838 B du at its snapshot, 24 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 16.077h /
drivers2 17.581h / pack10 16.081h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS72-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 18874 B,
logs 8, scratch ABSENT (done); carried DF tokens from TMPIMAGE65 probe
8427184128, TMPIMAGE64 probe
8442720256, TMPIMAGE63 probe 8446853120, TMPIMAGE62 probe
8456630272, TMPIMAGE61 probe 8462839808, TMPIMAGE60 probe
8465141760, ASSETS72 start token
8426840064),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage66-census.log` (probe
2026-12-12T04:23:15+02:00, cutoff 2026-12-11T04:23:15+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
release57 audit PRESENT 31805 logs 5 scratch ABSENT (done);
hangsynth57 audit ABSENT logs 1 scratch ABSENT;
assets72 audit PRESENT 18874 logs 8 scratch ABSENT (done);
health85 audit PRESENT 15544 logs 16 scratch PRESENT;
push157 audit PRESENT 3616 logs 3 scratch ABSENT (done);
phoneready9 audit ABSENT logs 0 scratch ABSENT;
status66 audit ABSENT logs 0 scratch ABSENT;
tmpimage66 audit ABSENT logs 1 scratch PRESENT;
tmpimage65 audit PRESENT 19112 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-assets72 phase-hangsynth57 phase-health85
phase-phoneready9 phase-push157 phase-release57 phase-status66
phase-tmpimage66.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
1 of 7 briefed excl. own (health85 2500 ACTIVE;
release57/hangsynth57/assets72/push157/phoneready9/status66 no dir
at snapshot; audits present for release57/assets72/health85/
push157, absent for hangsynth57/phoneready9/status66/tmpimage66,
as above).
Own `phase-tmpimage66` excluded from counts.
Churn TMPIMAGE65 probe (04:21:59) -> this probe (04:23:15):
`phase-assets72` 0 B dir gone,
`phase-hangsynth56` 0 B dir gone,
`phase-health84` 17537 B dir gone,
`phase-photorec7` 0 B dir gone,
`phase-release57` 5137 B dir gone;
new `phase-health85` 2500 B (ACTIVE briefed).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8427536384 at probe
(census log). TMPIMAGE65 probe token 8427184128, TMPIMAGE64 probe token 8442720256, TMPIMAGE63
probe token 8446853120, TMPIMAGE62
probe token 8456630272, TMPIMAGE61
probe token 8462839808, TMPIMAGE60 probe token 8465141760,
ASSETS72 start token
8426840064 carried here
in arithmetic (older tokens above).
Arithmetic: 8427536384-8427184128=352256
Arithmetic: 8427536384-8442720256=-15183872
Arithmetic: 8427536384-8446853120=-19316736
Arithmetic: 8427536384-8456630272=-29093888
Arithmetic: 8427536384-8462839808=-35303424
Arithmetic: 8427536384-8465141760=-37605376
Arithmetic: 8427536384-8426840064=696320
Live free above TMPIMAGE65 probe by 352256 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8427536384 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 26
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 21
- NONZERO_TOTAL_BYTES_DEPTH2 7617640
- NONZERO_TOTAL_BYTES_DU 1366764664
- ALL_PHASE_DU_TOTAL 1367087495
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-65 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (21; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage66` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (release57/hangsynth57/assets72/
health85/push157/phoneready9/status66 + own — present as dir
at snapshot: health85 2500 ACTIVE);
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
not briefed ACTIVE this lane; assets72/hangsynth56/health84/
photorec7/release57 gone vs TMPIMAGE65, health85 ACTIVE briefed).

## Delta vs TMPIMAGE65

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE65:
drivers2 newest 2026-12-11T21:56:52+02:00 (`.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE65 snapshot: `tmp/phase-assets72` 0,
`tmp/phase-hangsynth56` 0, `tmp/phase-health84` 17537,
`tmp/phase-photorec7` 0, `tmp/phase-release57` 5137.
New at census snapshot: `phase-health85` 2500 (ACTIVE briefed).
Phase dirs excl. own 30 -> 26 (-4 net: +1 new -5 gone).
Depth≤2 nonzero total 7637814 -> 7617640 (-20174; new health85
+2500, gone assets72 -0, hangsynth56 -0,
health84 -17537, photorec7 -0, release57 -5137, net -20174).
Arithmetic: 7617640-7637814=-20174
Arithmetic: 1366764664-1366784838=-20174
Arithmetic: 1367087495-1367107669=-20174
Arithmetic: 26-30=-4
Arithmetic: 5-6=-1
Arithmetic: 21-24=-3
Arithmetic: 2500-17537-5137=-20174
Arithmetic: 11997+1668659+2500+117808+5816676=7617640
Arithmetic: 430722241+929689528+2500+117808+6232587=1366764664
Arithmetic: 1366764664+322831=1367087495
DU nonzero total 1366784838 -> 1366764664 (-20174). All-phase du
total 1367107669 -> 1367087495 (-20174). Zero count 24 -> 21
(depth≤2; assets72+hangsynth56+photorec7 zero gone,
health84+release57 nonzero gone, health85 nonzero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:23:15. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.560h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.056h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health85 | 2500 | 2500 | 1 | 2026-12-12T04:22:53+02:00 | 2026-12-12T04:22:53+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 8.674h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.060h remaining) |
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

Totals: PHASE_DIRS_EXCL_OWN 26 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 21 depth≤2; briefed-ACTIVE dirs present
health85 at snapshot).
Nonzero depth≤2 total 7617640 B; nonzero `du -sb` total
1366764664 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367087495 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (8.674h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(6.440h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:23:15+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE65/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:23:15 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE65 tokens
(untouched vs TMPIMAGE65); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 16.056 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.560 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.060 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:23:15+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.056h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.560h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.060h). Live depth≤2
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
release57/hangsynth57/assets72/health85/push157/phoneready9/
status66/tmpimage66 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE65 hours 16.077/17.581/16.081 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage66.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 26, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 21 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7617640,
NONZERO_TOTAL_BYTES_DU 1366764664, ALL_PHASE_DU_TOTAL 1367087495,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.056/17.560/16.060,
prior 16.077/17.581/16.081,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-release57
tmp/phase-hangsynth57
tmp/phase-assets72 tmp/phase-health85
tmp/phase-push157 tmp/phase-phoneready9
tmp/phase-status66 tmp/phase-tmpimage66
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-health84
tmp/phase-hangsynth56 tmp/phase-photorec7
tmp/phase-tmpimage65
tmp/stockxbl/xbl.elf,
delta arithmetic 7617640-7637814=-20174,
1366764664-1366784838=-20174, 1367087495-1367107669=-20174,
26-30=-4, 5-6=-1, 21-24=-3,
8427536384, 8427184128, 8442720256, 8446853120, 8456630272, 8462839808, 8465141760, 8426840064,
31805, 18874, 15544, 3616, 19112, 2500, 17537, 5137,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage66-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage66/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage66-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage66-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage66-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage66-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage66.py`,
`logs/phase-tmpimage66-*.log`.
