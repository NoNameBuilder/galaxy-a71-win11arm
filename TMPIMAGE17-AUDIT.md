# TMPIMAGE17 audit — `tmp/phase-*` census #17 (REPORT ONLY)

Lane TMPIMAGE17. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs). Scratch only
`tmp/phase-tmpimage17/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage17-*.log`. Harness:
`scripts/test-tmpimage17.py`.

Sources read: `TMPIMAGE16-AUDIT.md` (27 dirs excl. own, 5 nonzero
7618447 B depth≤2 / 1366765471 B du, 22 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio crossings 2026-12-12T20:26:37+02:00
fd10 / 2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00
pack10, 17.814/19.318/17.818h remaining then at its 02:37:46 probe,
conditional 1366644356 B), `ASSETS29-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below; no carried
tokens used live), live `tmp/` listdir + census log. Primary
evidence: `logs/phase-tmpimage17-census.log` (probe
2026-12-12T02:39:48+02:00, cutoff 2026-12-11T02:39:48+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
assets29 audit ABSENT logs 3 scratch PRESENT;
release26 audit PRESENT 34243 B logs 4 scratch PRESENT;
health49 audit PRESENT 13595 B logs 18 scratch absent;
push113 audit ABSENT logs 6 scratch PRESENT;
status34 audit PRESENT 39606 B logs 1 scratch PRESENT;
hangsynth30 audit ABSENT logs 0 scratch PRESENT;
stocksess2 audit PRESENT 10133 B logs 0 scratch PRESENT;
tmpimage17 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-assets29 phase-hangsynth30 phase-health49
phase-push113 phase-release26 phase-status34 phase-stocksess2
phase-tmpimage17.
Only phase-assets29/phase-hangsynth30/phase-push113/
phase-release26/phase-status34/phase-stocksess2 present as
briefed-ACTIVE phase-* dirs at census snapshot (6 of 7 briefed;
health49 no dir). Own `phase-tmpimage17` excluded from counts.
Churn inside census minute: hangsynth30/stocksess2/health50
dirs appeared ~02:39 during probe window (snapshot only).

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 32
- NONZERO_PHASE_DIRS_LIVE 8
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7669172
- NONZERO_TOTAL_BYTES_DU 1366816196
- ALL_PHASE_DU_TOTAL 1367139027
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-16 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. briefed-ACTIVE `phase-push113` and
`phase-stocksess2` empty, and `phase-muperfect` du 322831 below
depth2). `phase-*.txt` files and other non-dir `tmp/` entries
excluded from phase-* dir counts. Own scratch
`phase-tmpimage17` excluded. Deep = walk entry count below
depth≤2 dirs (indicator only).

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (release26/health49/push113/status34/
assets29/hangsynth30/stocksess2 + own — only assets29/
hangsynth30/push113/release26/status34/stocksess2 present as
phase-* dirs at census snapshot; health49 no dir present);
STALE-CANDIDATE =
not active/keeper AND mtime older than 24h at probe (cutoff
above; both dir mtime and newest depth≤2 mtime checked, exact
mtimes in table), EXCEPT fd10/drivers2/pack10 use TMPRECLAIM1/
TMPIMAGE16 guard times — now < crossing = HOLD-not-stale (below),
now past crossing + untouched would be STALE-SPEC (below);
KEEPER = `tmp/stockxbl/xbl.elf` (below, never candidate);
ZERO = depth≤2 size 0. All other <24h dirs are ACTIVE-UNKNOWN,
conservatively not candidates this lane.

## Delta vs TMPIMAGE16

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659 du 929689528,
`tmp/phase-drivers2` 11997 du 430722241, `tmp/phase-pack10`
5816676 du 6232587, `tmp/phase-ipa` 117808 du 117808,
`tmp/phase-muperfect` 0 du 322831 — all PRESENT-UNCHANGED.
Gone since TMPIMAGE16 (owner-cleaned/landed): nonzero
`phase-assets28` 3307, zero `phase-status33`.
New at census snapshot: nonzero `phase-assets29` 3215,
`phase-hangsynth30` 22592, `phase-release26` 22142,
`phase-status34` 6083 (all briefed ACTIVE),
zero `phase-push113` (briefed ACTIVE), zero
`phase-stocksess2` (briefed ACTIVE), zero `phase-health50`
(not briefed, appeared during census).
Phase dirs excl. own 27 -> 32 (+5 net).
Depth≤2 nonzero total 7618447 -> 7669172 (+50725).
Arithmetic: 7669172-7618447=50725
Arithmetic: 54032-3307=50725
Arithmetic: 3215+22592+22142+6083=54032
Arithmetic: 32-27=5
DU nonzero total 1366765471 -> 1366816196 (+50725). All-phase du
total 1367088302 -> 1367139027 (+50725). Zero count 22 -> 24
(depth≤2; gone zero status33, new zero health50/push113/
stocksess2; gone nonzero assets28, new nonzero assets29/
hangsynth30/release26/status34). FD10/drivers2 du >> depth2
from deep trees below depth2. Churn during census minute is
volatile — snapshot only.
Arithmetic: 1366816196-1366765471=50725
Arithmetic: 1367139027-1367088302=50725
Arithmetic: -3307+54032=50725

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 02:39:48.

| Dir | du -sb B | Depth≤2 B | Files | Deep | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 27643 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 17.780h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 941 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 19.284h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 5 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 17.784h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 0 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 6.951h) |
| tmp/phase-hangsynth30 | 22592 | 22592 | 1 | 0 | 2026-12-12T02:39:15+02:00 | 2026-12-12T02:39:42+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-release26 | 22142 | 22142 | 1 | 0 | 2026-12-12T02:39:43+02:00 | 2026-12-12T02:39:43+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-status34 | 6083 | 6083 | 1 | 0 | 2026-12-12T02:38:36+02:00 | 2026-12-12T02:38:36+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-assets29 | 3215 | 3215 | 1 | 0 | 2026-12-12T02:38:56+02:00 | 2026-12-12T02:38:56+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-amssrecover | 0 | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health50 | 0 | 0 | 0 | 0 | 2026-12-12T02:39:41+02:00 | 2026-12-12T02:39:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 45 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-preinj | 0 | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push113 | 0 | 0 | 0 | 0 | 2026-12-12T02:38:44+02:00 | 2026-12-12T02:38:44+02:00 | ACTIVE (briefed in-flight; ZERO size) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-stocksess2 | 0 | 0 | 0 | 0 | 2026-12-12T02:39:34+02:00 | 2026-12-12T02:39:34+02:00 | ACTIVE (briefed in-flight; ZERO size) |
| tmp/phase-taswin | 0 | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 32 (NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 24 depth≤2, incl. 2 briefed-ACTIVE zero).
Nonzero depth≤2 total 7669172 B; nonzero `du -sb` total
1366816196 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367139027 B). Oldest dir mtime
is phase-drivers2 2026-12-11T19:05:26+02:00 (7.573h old);
every dir is <24h by both dir and newest measures, none
crosses cutoff 2026-12-11T02:39:48+02:00. All `du -sb` rc0,
no timeout/partial (DU_PARTIALS []).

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

Carried from TMPIMAGE16/TMPRECLAIM1, re-timed live at probe
02:39:48 (hours-to-crossing recomputed from guard crossing
minus probe; live newest+24h computed from live newest mtime).
Guard trio byte-identical + dir-mtime-identical + depth≤2-
identical + newest-identical to TMPIMAGE16 tokens
(untouched=True in census log); probe is BEFORE every
crossing, so verdict is HOLD, not STALE-SPEC, reclaimable
now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 17.780 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 19.284 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 17.784 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T02:39:48+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 17.780h), before
2026-12-12T21:56:52+02:00 (drivers2, 19.284h), and before
2026-12-12T20:26:51+02:00 (pack10, 17.784h). Live depth≤2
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
release26/hangsynth30/health49/assets29/status34/stocksess2/
push113 unless superseded explicitly); G4 path ≠ tmp/stockxbl and
tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(drivers2 dir 19:05:26 but guard newest 21:56:52, ipa 19:42:46,
touch 19:50:13, then fd10/pack10 20:26, checkfix 20:39,
winhostspec 21:20) — re-census then.

## Harness / seed / cleanup

`scripts/test-tmpimage17.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 32, NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7669172,
NONZERO_TOTAL_BYTES_DU 1366816196, ALL_PHASE_DU_TOTAL 1367139027,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 17.780/19.284/17.784, HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, ACTIVE dirname tokens tmp/phase-release26
tmp/phase-hangsynth30 tmp/phase-health49 tmp/phase-assets29
tmp/phase-status34 tmp/phase-stocksess2 tmp/phase-push113
tmp/phase-tmpimage17 tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf, delta arithmetic
7669172-7618447=50725, 32-27=5,
1366816196-1366765471=50725, 1367139027-1367088302=50725,
REPORT ONLY);
live assert (`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage17-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage17/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage17-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage17-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage17-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage17-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage17.py`,
`logs/phase-tmpimage17-*.log`.
