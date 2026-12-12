# TMPIMAGE39 audit — `tmp/phase-*` census #39 (REPORT ONLY)

Lane TMPIMAGE39. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage39/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage39-*.log`. Harness:
`scripts/test-tmpimage39.py`.

Sources read: `TMPIMAGE38-AUDIT.md` (28 dirs excl. own, 5 nonzero
7617649 B depth≤2 / 1366764673 B du, 23 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio fd10 17.040h / drivers2 18.544h /
pack10 17.044h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS48-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 16247 B,
logs 3, scratch PRESENT at probe snapshot; carried DF_FREE
8990584832 ASSETS48 start / 8990281728 ASSETS48 end,
8993738752 TMPIMAGE38 probe, 8996335616 TMPIMAGE37 probe,
8999919616 ASSETS47 start, 9004142592 TMPIMAGE36 probe),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage39-census.log` (probe
2026-12-12T03:26:14+02:00, cutoff 2026-12-11T03:26:14+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
release37 audit PRESENT 36183 B logs 5 scratch ABSENT;
hangsynth41 audit PRESENT 62572 B at acpi/HANGSYNTH41-AUDIT.md
logs 5 scratch ABSENT;
assets48 audit PRESENT 16247 B logs 3 scratch PRESENT;
push134 audit PRESENT 3953 B logs 4 scratch ABSENT;
status47 audit ABSENT logs 1 scratch PRESENT;
pitgate3 audit PRESENT 8155 B logs 6 scratch ABSENT;
health65 audit PRESENT 15046 B logs 15 scratch PRESENT;
tmpimage39 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-assets48 phase-hangsynth41 phase-health65
phase-pitgate3 phase-push134 phase-release37 phase-status47
phase-tmpimage39.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
3 of 7 briefed excl. own (assets48/health65/status47 present,
all nonzero ACTIVE; release37/hangsynth41/push134/pitgate3
no dir at snapshot; audits present for
release37/hangsynth41/assets48/push134/pitgate3/health65,
absent for status47/tmpimage39, as above).
Own `phase-tmpimage39` excluded from counts.
Churn TMPIMAGE38 probe (03:24:13) -> this probe (03:26:14):
`phase-assets47` 2509 B, `phase-release37` 0 B,
`phase-pitgate3` 0 B dirs gone (assets47/release37 were
briefed ACTIVE at 38; pitgate3 was ACTIVE-UNKNOWN zero);
`phase-assets48` 2190 B, `phase-health65` 15046 B,
`phase-status47` 8793 B, `phase-push135` 0 B present at
snapshot (assets48/status47/health65 briefed ACTIVE;
push135 not briefed, ACTIVE-UNKNOWN, appeared during census
minutes). `phase-hangsynth41`/`phase-release37` also seen in
an initial listdir minutes before the probe and gone at the
probe snapshot. Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8989331456 at probe
(census log). TMPIMAGE38 probe token 8993738752, ASSETS48
start token 8990584832 / end token 8990281728, TMPIMAGE37
probe token 8996335616, ASSETS47 start token 8999919616,
TMPIMAGE36 probe token 9004142592 carried below in arithmetic.
Arithmetic: 8989331456-8993738752=-4407296
Arithmetic: 8989331456-8990584832=-1253376
Arithmetic: 8989331456-8990281728=-950272
Arithmetic: 8989331456-8996335616=-7004160
Arithmetic: 8989331456-8999919616=-10588160
Arithmetic: 8989331456-9004142592=-14811136
Live free below TMPIMAGE38 probe by 4407296 B, below ASSETS48
start by 1253376 B; DF volatile, no per-lane attribution,
re-measure live before any build. Notable: 8989331456 token
carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7641169
- NONZERO_TOTAL_BYTES_DU 1366788193
- ALL_PHASE_DU_TOTAL 1367111024
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-38 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage39` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (release37/hangsynth41/assets48/
push134/status47/pitgate3/health65 + own — present as dir at
snapshot: assets48 (nonzero ACTIVE), health65 (nonzero
ACTIVE), status47 (nonzero ACTIVE));
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — now < crossing =
HOLD-not-stale (below), now past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa and phase-push135, not briefed
ACTIVE this lane).

## Delta vs TMPIMAGE38

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (`tmp/phase-assets47` 2509,
`tmp/phase-release37` 0, `tmp/phase-pitgate3` 0 gone, see below).
New at census snapshot: `phase-assets48` 2190 (ACTIVE briefed,
nonzero), `phase-health65` 15046 (ACTIVE briefed, nonzero),
`phase-status47` 8793 (ACTIVE briefed, nonzero),
`phase-push135` 0 (not briefed, ACTIVE-UNKNOWN).
Gone vs TMPIMAGE38 snapshot: `tmp/phase-assets47` 2509
(was ACTIVE), `phase-release37` 0 (was ACTIVE zero),
`phase-pitgate3` 0 (was ACTIVE-UNKNOWN zero).
Phase dirs excl. own 28 -> 29 (+1 net: +4 new -3 gone).
Depth≤2 nonzero total 7617649 -> 7641169 (+23520; gone
assets47 2509, new assets48 2190 + health65 15046 +
status47 8793).
Arithmetic: 7641169-7617649=23520
Arithmetic: 1366788193-1366764673=23520
Arithmetic: 1367111024-1367087504=23520
Arithmetic: 29-28=1
Arithmetic: 7-5=2
Arithmetic: 22-23=-1
Arithmetic: 1668659+11997+5816676+117808+2190+15046+8793=7641169
Arithmetic: 929689528+430722241+6232587+117808+2190+15046+8793=1366788193
Arithmetic: 1366788193+322831=1367111024
Arithmetic: 2190+15046+8793-2509=23520
DU nonzero total 1366764673 -> 1366788193 (+23520). All-phase du
total 1367087504 -> 1367111024 (+23520). Zero count 23 -> 22
(depth≤2; assets47 nonzero gone, release37/pitgate3 zero gone,
assets48/health65/status47 nonzero new, push135 zero new).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 03:26:14. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 17.006h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 18.511h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 17.010h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 7.724h) |
| tmp/phase-assets48 | 2190 | 2190 | 1 | 2026-12-12T03:25:15+02:00 | 2026-12-12T03:25:15+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-health65 | 15046 | 15046 | 1 | 2026-12-12T03:26:14+02:00 | 2026-12-12T03:26:14+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-status47 | 8793 | 8793 | 1 | 2026-12-12T03:24:58+02:00 | 2026-12-12T03:24:58+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push135 | 0 | 0 | 0 | 2026-12-12T03:26:01+02:00 | 2026-12-12T03:26:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
assets48/health65/status47 at snapshot).
Nonzero depth≤2 total 7641169 B; nonzero `du -sb` total
1366788193 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367111024 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (7.724h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00 but newest 21:56:52;
every dir is <24h by both dir and newest measures, none crosses
cutoff 2026-12-11T03:26:14+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE38/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 03:26:14 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical + newest-identical to TMPIMAGE38 tokens
(untouched vs TMPIMAGE38); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 17.006 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 18.511 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 17.010 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T03:26:14+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 17.006h), before
2026-12-12T21:56:52+02:00 (drivers2, 18.511h), and before
2026-12-12T20:26:51+02:00 (pack10, 17.010h). Live depth≤2
newest+24h for fd10 is 2026-12-12T20:26:13+02:00 (24s before
guard crossing, from a deeper newest file at TMPRECLAIM1);
drivers2/pack10 live crossings equal guard crossings. If a
future probe is past a crossing AND du/depth2/dir-mtime/
newest unchanged (untouched), that dir becomes STALE-SPEC
with guard sizes above (fd10 929689528, drivers2 430722241,
pack10 6232587, conditional total 1366644356); if touched,
re-time from new newest mtime.

Timing spec: re-census AFTER each crossing above before any
deletion decision. At execution all guards must pass or
verdict reverts to HOLD: G1 re-run `du -sb` == token size
(929689528 / 430722241 / 6232587); G2 now ≥ crossing AND
newest mtime unchanged (re-walk depth≤4-ish, TMPRECLAIM1
newest files); G3 recheck audits/logs <1h — stem still
matches no active lane (briefed set then-current, not
release37/hangsynth41/assets48/push134/status47/pitgate3/
health65 unless superseded explicitly); G4 path ≠ tmp/stockxbl
and tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.
Token: reclaim-after-crossings+G1..G6

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(drivers2 dir 19:05:26 but guard newest 21:56:52, ipa 19:42:46,
touch 19:50:13, then fd10/pack10 20:26, checkfix 20:39,
winhostspec 21:20) — re-census then. Prior TMPIMAGE38 hours
17.040/18.544/17.044 at its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage39.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7641169,
NONZERO_TOTAL_BYTES_DU 1366788193, ALL_PHASE_DU_TOTAL 1367111024,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 17.006/18.511/17.010, HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-release37 tmp/phase-hangsynth41
tmp/phase-assets48 tmp/phase-push134 tmp/phase-status47
tmp/phase-pitgate3 tmp/phase-health65 tmp/phase-tmpimage39
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10 tmp/phase-ipa
tmp/phase-tmpimage38 tmp/phase-assets47 tmp/phase-assets48
tmp/phase-health65 tmp/phase-status47 tmp/phase-push135
tmp/stockxbl/xbl.elf, delta arithmetic 7641169-7617649=23520,
1366788193-1366764673=23520, 1367111024-1367087504=23520,
29-28=1, 7-5=2, 22-23=-1, 8989331456, 8993738752, 8990584832,
8990281728, 8996335616, 8999919616, 9004142592, REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage39-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage39/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage39-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage39-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage39-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage39-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage39.py`,
`logs/phase-tmpimage39-*.log`.
