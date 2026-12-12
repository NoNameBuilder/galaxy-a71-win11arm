# TMPIMAGE8 audit — `tmp/phase-*` census #8 (REPORT ONLY)

Lane TMPIMAGE8. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs). Scratch only
`tmp/phase-tmpimage8/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage8-*.log`. Harness:
`scripts/test-tmpimage8.py`.

Sources read: `TMPIMAGE7-AUDIT.md` (28 dirs excl. own, 6 nonzero
7656110 B depth≤2 / 1366803134 B du, 22 zero, stale 0, stockxbl
keeper 4194304 B), `TMPRECLAIM1-AUDIT.md` (fd10/drivers2/pack10
HOLD <24h, guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, conditional
total 1366644356 B), `DISKGROWTH1-AUDIT.md` (transient ~377024512 B
freed by probe, no persistent growth), live `tmp/` listdir + census
log. Primary evidence: `logs/phase-tmpimage8-census.log` (probe
2026-12-12T01:59:46+02:00, cutoff 2026-12-11T01:59:46+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
status20 audit ABSENT logs 1 scratch PRESENT;
release16 audit present logs 6 scratch absent;
hangsynth18 audit ABSENT logs 7 scratch absent;
health30 audit ABSENT logs 16 scratch PRESENT;
webpit2 audit ABSENT logs 0 scratch PRESENT;
push96 audit present logs 9 scratch absent at census snapshot
(present in 01:59:08 initial listdir, cleaned before census rows).
ACTIVE_NAMES phase-status20 phase-release16 phase-hangsynth18
phase-health30 phase-webpit2 phase-push96 phase-tmpimage8.
Only phase-status20/phase-health30/phase-webpit2 present as
phase-* dirs at census snapshot. Own `phase-tmpimage8` excluded
from counts.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7621370
- NONZERO_TOTAL_BYTES_DU 1366768394
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-7 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. briefed-ACTIVE `phase-health30`
empty, and `phase-muperfect` du 322831 below depth2).
`phase-*.txt` files and other non-dir `tmp/` entries excluded
from phase-* dir counts. Own scratch `phase-tmpimage8` excluded.
Deep = walk entry count below depth≤2 dirs (indicator only).

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status20/release16/hangsynth18/
health30/webpit2/push96 + own — only status20/health30/webpit2
present as phase-* dirs at census snapshot; release16/
hangsynth18/push96 no dirs present); STALE-CANDIDATE =
not active/keeper AND mtime older than 24h at probe (cutoff
above; both dir mtime and newest depth≤2 mtime checked, exact
mtimes in table), EXCEPT fd10/drivers2/pack10 use TMPRECLAIM1
guard times — now < crossing = HOLD-not-stale (below);
KEEPER = `tmp/stockxbl/xbl.elf` (below, never candidate);
ZERO = depth≤2 size 0. All other <24h dirs are ACTIVE-UNKNOWN,
conservatively not candidates this lane.

## Delta vs TMPIMAGE7

TMPIMAGE7 nonzero unknowns unchanged at depth≤2 and du (exact):
`tmp/phase-fd10` 1668659 du 929689528, `tmp/phase-drivers2`
11997 du 430722241, `tmp/phase-pack10` 5816676 du 6232587,
`tmp/phase-ipa` 117808 du 117808 — all PRESENT-UNCHANGED.
Gone since TMPIMAGE7 (owner-cleaned/landed): `phase-hangsynth16`
36831, `phase-status15` 4139, zero `phase-health25`.
New at census snapshot: `phase-status20` 3913 (briefed ACTIVE),
`phase-webpit2` 2317 (briefed ACTIVE), zero `phase-health30`
(briefed ACTIVE). `phase-push96` present in 01:59:08 initial
listdir, absent at census rows (cleaned mid-interval, audit
present). Depth≤2 nonzero total 7656110 → 7621370
(-34740 = -36831 -4139 +3913 +2317). DU nonzero total
1366803134 → 1366768394 (-34740). All-phase du total
1367125965 → 1367091225 (-34740). FD10/drivers2 du ≫ depth2
from deep trees below depth2. Churn during census minute is
volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 01:59:46.

| Dir | du -sb B | Depth≤2 B | Files | Deep | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 27643 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 18.447h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 941 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 19.951h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 5 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 18.451h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 0 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 6.283h) |
| tmp/phase-status20 | 3913 | 3913 | 1 | 0 | 2026-12-12T01:59:10+02:00 | 2026-12-12T01:59:10+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-webpit2 | 2317 | 2317 | 1 | 0 | 2026-12-12T01:59:13+02:00 | 2026-12-12T01:59:13+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-health30 | 0 | 0 | 0 | 0 | 2026-12-12T01:59:00+02:00 | 2026-12-12T01:59:00+02:00 | ACTIVE (briefed in-flight; ZERO size) |
| tmp/phase-amssrecover | 0 | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 45 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-preinj | 0 | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 depth≤2, incl. 1 briefed-ACTIVE zero).
Nonzero depth≤2 total 7621370 B; nonzero `du -sb` total
1366768394 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367091225 B). Oldest dir mtime
is phase-drivers2 2026-12-11T19:05:26+02:00 (6.906h old);
every dir is <24h by both dir and newest measures, none
crosses cutoff 2026-12-11T01:59:46+02:00.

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

Carried from TMPRECLAIM1, re-timed at probe 01:59:46.
Sizes byte-identical to TMPIMAGE7/TMPRECLAIM1 tokens.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (newest+24h, TMPRECLAIM1) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 18.447 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 19.951 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 18.451 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Timing spec: re-census AFTER each crossing above before any
deletion decision. At execution all guards must pass or
verdict reverts to HOLD: G1 re-run `du -sb` == token size
(929689528 / 430722241 / 6232587); G2 now ≥ crossing AND
newest mtime unchanged (re-walk depth≤4-ish, TMPRECLAIM1
newest files); G3 recheck audits/logs <1h — stem still
matches no active lane (briefed set then-current, not
status20/release16/hangsynth18/health30/webpit2/push96
unless superseded explicitly); G4 path ≠ tmp/stockxbl and
tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(ipa 19:42:46, touch 19:50:13, then fd10/pack10 20:26,
drivers2 newest 21:56:52) — re-census then. DISKGROWTH1
transient was already freed; no persistent growth claimed
here from du alone.

## Harness / seed / cleanup

`scripts/test-tmpimage8.py` (stdlib, `nice -n 10`): audit
tokens (PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7621370,
NONZERO_TOTAL_BYTES_DU 1366768394, STALE_CANDIDATE_COUNT 0,
STALE_CANDIDATE_TOTAL_BYTES 0, conditional total 1366644356
+ arithmetic tokens, STOCKXBL_PRESENT True,
STOCKXBL_XBL_ELF_PRESENT True, 4194304, guard crossings
2026-12-12T20:26:37+02:00 / 2026-12-12T21:56:52+02:00 /
2026-12-12T20:26:51+02:00, hours remaining 18.447/19.951/
18.451, HOLD-not-stale, ACTIVE dirname tokens
tmp/phase-status20 tmp/phase-health30 tmp/phase-webpit2
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/stockxbl/xbl.elf, REPORT ONLY);
live assert (`tmp/stockxbl/xbl.elf` present as file, size
4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage8-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage8/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage8-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage8-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage8-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage8-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage8.py`,
`logs/phase-tmpimage8-*.log`.
