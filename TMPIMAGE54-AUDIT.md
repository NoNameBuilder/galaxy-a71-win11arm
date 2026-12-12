# TMPIMAGE54 audit — `tmp/phase-*` census #54 (REPORT ONLY)

Lane TMPIMAGE54. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage54/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage54-*.log`. Harness:
`scripts/test-tmpimage54.py`.

Sources read: `TMPIMAGE53-AUDIT.md` (30 dirs excl. own, 5 nonzero
7617807 B depth≤2 / 1366764831 B du at its snapshot, 25 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 16.474h /
drivers2 17.978h / pack10 16.478h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS61-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below,
logs 3, scratch PRESENT; carried DF_FREE tokens from
TMPIMAGE53 probe 8511963136, TMPIMAGE52 probe 8513777664,
TMPIMAGE51 probe 8518135808, TMPIMAGE50 probe 8523534336),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage54-census.log` (probe
2026-12-12T03:59:56+02:00, cutoff 2026-12-11T03:59:56+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
release48 audit PRESENT 36687 logs 5 scratch ABSENT;
hangsynth49 audit ABSENT logs 6 scratch ABSENT;
status57 audit PRESENT 48149 logs 4 scratch ABSENT;
photorec5 audit PRESENT 10996 logs 5 scratch ABSENT;
assets61 audit ABSENT logs 3 scratch PRESENT;
health77 audit ABSENT logs 5 scratch PRESENT;
push145 audit ABSENT logs 0 scratch PRESENT;
tmpimage54 audit ABSENT logs 1 scratch PRESENT;
tmpimage53 audit PRESENT 18335 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-release48 phase-hangsynth49 phase-status57
phase-photorec5 phase-assets61 phase-health77 phase-push145
phase-tmpimage54.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
3 of 6 briefed excl. own (assets61 2083 ACTIVE,
health77 zero ACTIVE, push145 zero ACTIVE; release48/
hangsynth49/status57/photorec5 no dir at snapshot;
audits present for release48/status57/photorec5/tmpimage53,
absent for hangsynth49/assets61/health77/push145/tmpimage54,
as above).
Own `phase-tmpimage54` excluded from counts.
Churn TMPIMAGE53 probe (03:58:11) -> this probe (03:59:56):
`phase-assets60` 2667 B dir gone,
`phase-hangsynth49` 0 B dir gone,
`phase-health76` 0 B dir gone,
`phase-outcomerc2` 0 B dir gone,
`phase-push144` 0 B dir gone;
new `phase-assets61` 2083 B (ACTIVE briefed),
`phase-health77` 0 B (ACTIVE briefed),
`phase-push145` 0 B (ACTIVE briefed).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8503881728 at probe
(census log). TMPIMAGE53 probe token 8511963136, TMPIMAGE52
probe token 8513777664, TMPIMAGE51 probe token 8518135808,
TMPIMAGE50 probe token 8523534336 carried here in arithmetic.
Arithmetic: 8503881728-8511963136=-8081408
Arithmetic: 8503881728-8513777664=-9895936
Arithmetic: 8503881728-8518135808=-14254080
Arithmetic: 8503881728-8523534336=-19652608
Arithmetic: 8503881728-8529780736=-25899008
Live free below TMPIMAGE53 probe by 8081408 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8503881728 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7617223
- NONZERO_TOTAL_BYTES_DU 1366764247
- ALL_PHASE_DU_TOTAL 1367087078
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-53 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage54` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (release48/hangsynth49/status57/
photorec5/assets61/health77/push145 + own — present as dir
at snapshot: assets61 2083 ACTIVE, health77 zero ACTIVE,
push145 zero ACTIVE);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — now < crossing =
HOLD-not-stale (below), now past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed
ACTIVE this lane).

## Delta vs TMPIMAGE53

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged;
drivers2 depth≤2 newest this lane 21:56:52 equals guard newest,
see timing spec).
Gone vs TMPIMAGE53 snapshot: `tmp/phase-assets60` 2667,
`tmp/phase-hangsynth49` 0, `tmp/phase-health76` 0,
`tmp/phase-outcomerc2` 0, `tmp/phase-push144` 0.
New at census snapshot: `phase-assets61` 2083 (ACTIVE briefed),
`phase-health77` 0 (ACTIVE briefed),
`phase-push145` 0 (ACTIVE briefed);
Phase dirs excl. own 30 -> 28 (2 net: +3 new -5 gone).
Depth≤2 nonzero total 7617807 -> 7617223 (-584; new assets61
+2083 + health77 +0 + push145 +0, gone assets60 +2667 +
hangsynth49 +0 + health76 +0 + outcomerc2 +0 + push144 +0,
net -584).
Arithmetic: 7617223-7617807=-584
Arithmetic: 1366764247-1366764831=-584
Arithmetic: 1367087078-1367087662=-584
Arithmetic: 28-30=-2
Arithmetic: 5-5=0
Arithmetic: 23-25=-2
Arithmetic: 2083-2667=-584
Arithmetic: 2083+11997+1668659+117808+5816676=7617223
Arithmetic: 2083+430722241+929689528+117808+6232587=1366764247
Arithmetic: 1366764247+322831=1367087078
DU nonzero total 1366764831 -> 1366764247 (-584). All-phase du
total 1367087662 -> 1367087078 (-584). Zero count 25 -> 23
(depth≤2; assets60 nonzero gone, hangsynth49+health76+outcomerc2+push144 zero gone, assets61 nonzero new, health77+push145 zero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 03:59:56. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets61 | 2083 | 2083 | 1 | 2026-12-12T03:59:07+02:00 | 2026-12-12T03:59:07+02:00 | ACTIVE (briefed in-flight, nonzero) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.949h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 16.445h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health77 | 0 | 0 | 0 | 2026-12-12T03:59:06+02:00 | 2026-12-12T03:59:06+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 8.286h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 16.449h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push145 | 0 | 0 | 0 | 2026-12-12T03:59:55+02:00 | 2026-12-12T03:59:55+02:00 | ZERO ACTIVE (briefed in-flight) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
assets61/health77/push145 at snapshot).
Nonzero depth≤2 total 7617223 B; nonzero `du -sb` total
1366764247 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367087078 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (8.286h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00, depth≤2 newest
21:56:52 (guard newest); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T03:59:56+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE53/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 03:59:56 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE53 tokens
(untouched vs TMPIMAGE53); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 16.445 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.949 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 16.449 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T03:59:56+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 16.445h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.949h), and before
2026-12-12T20:26:51+02:00 (pack10, 16.449h). Live depth≤2
newest+24h for fd10 is 2026-12-12T20:26:13+02:00 (24s before
guard crossing); drivers2 live depth≤2 newest+24h
2026-12-12T21:56:52+02:00 equals guard crossing (guard newest
21:56:52 now also seen at depth≤2); pack10 live crossing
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
release48/hangsynth49/status57/photorec5/assets61/
health77/push145/tmpimage54 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE53 hours 16.474/17.978/16.478 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage54.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7617223,
NONZERO_TOTAL_BYTES_DU 1366764247, ALL_PHASE_DU_TOTAL 1367087078,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 16.445/17.949/16.449,
prior 16.474/17.978/16.478,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-release48
tmp/phase-hangsynth49 tmp/phase-status57
tmp/phase-photorec5 tmp/phase-assets61
tmp/phase-health77 tmp/phase-push145 tmp/phase-tmpimage54
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-assets60
tmp/phase-health76 tmp/phase-push144
tmp/phase-outcomerc2 tmp/phase-tmpimage53
tmp/stockxbl/xbl.elf,
delta arithmetic 7617223-7617807=-584,
1366764247-1366764831=-584, 1367087078-1367087662=-584,
28-30=-2, 5-5=0, 23-25=-2, 8503881728, 8511963136, 8513777664, 8518135808, 8523534336, 8529780736,
36687, 48149, 10996, 18335, 2083, 2667,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage54-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage54/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage54-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage54-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage54-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage54-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage54.py`,
`logs/phase-tmpimage54-*.log`.
