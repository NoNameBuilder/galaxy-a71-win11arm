# TMPIMAGE14 audit — `tmp/phase-*` census #14 (REPORT ONLY)

Lane TMPIMAGE14. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs). Scratch only
`tmp/phase-tmpimage14/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage14-*.log`. Harness:
`scripts/test-tmpimage14.py`.

Sources read: `TMPIMAGE13-AUDIT.md` (27 dirs excl. own, 4 nonzero
7615140 B depth≤2 / 1366762164 B du, 23 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio crossings 2026-12-12T20:26:37+02:00
fd10 / 2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00
pack10, 17.887/19.391/17.891h remaining then at its 02:33:24 probe,
conditional 1366644356 B), `ASSETS26-AUDIT.md` sibling
snapshot-or-absent (PRESENT this lane, 17804 B, trio present HOLD,
crossings carried above, conditional 1366644356 B carried),
live `tmp/` listdir + census log. Primary evidence:
`logs/phase-tmpimage14-census.log` (probe 2026-12-12T02:35:08+02:00,
cutoff 2026-12-11T02:35:08+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
status32 audit ABSENT logs 1 scratch PRESENT;
release24 audit PRESENT 33115 B logs 6 scratch absent (no
`phase-release24` dir at census);
hangsynth28 audit ABSENT logs 0 scratch PRESENT;
assets26 audit PRESENT 17804 B logs 8 scratch absent (no
`phase-assets26` dir at census rows);
health47 audit ABSENT logs 15 scratch PRESENT;
push111 audit PRESENT 6275 B logs 8 scratch absent (no
`phase-push111` dir at census);
devsess2 audit ABSENT logs 0 scratch absent (no `phase-devsess2`
dir at census rows).
ACTIVE_NAMES phase-assets26 phase-devsess2 phase-hangsynth28
phase-health47 phase-push111 phase-release24 phase-status32
phase-tmpimage14.
Only phase-hangsynth28/phase-health47/phase-status32 present as
briefed-ACTIVE phase-* dirs at census snapshot (3 of 7 briefed;
release24/assets26/push111/devsess2 no dir).
Own `phase-tmpimage14` excluded from counts.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7621053
- NONZERO_TOTAL_BYTES_DU 1366768077
- ALL_PHASE_DU_TOTAL 1367090908
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-13 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. briefed-ACTIVE `phase-hangsynth28`
and `phase-health47` empty, and `phase-muperfect` du 322831
below depth2).
`phase-*.txt` files and other non-dir `tmp/` entries
excluded from phase-* dir counts. Own scratch
`phase-tmpimage14` excluded. Deep = walk entry count below
depth≤2 dirs (indicator only).

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (release24/hangsynth28/health47/
assets26/status32/devsess2/push111 + own — only hangsynth28/
health47/status32 present as phase-* dirs at census snapshot;
release24/assets26/push111/devsess2 no dir present);
STALE-CANDIDATE =
not active/keeper AND mtime older than 24h at probe (cutoff
above; both dir mtime and newest depth≤2 mtime checked, exact
mtimes in table), EXCEPT fd10/drivers2/pack10 use TMPRECLAIM1/
TMPIMAGE13 guard times — now < crossing = HOLD-not-stale (below),
now past crossing + untouched would be STALE-SPEC (below);
KEEPER = `tmp/stockxbl/xbl.elf` (below, never candidate);
ZERO = depth≤2 size 0. All other <24h dirs are ACTIVE-UNKNOWN,
conservatively not candidates this lane.

## Delta vs TMPIMAGE13

Guard trio + `phase-ipa` unchanged at depth≤2 and du (exact):
`tmp/phase-fd10` 1668659 du 929689528, `tmp/phase-drivers2`
11997 du 430722241, `tmp/phase-pack10` 5816676 du 6232587,
`tmp/phase-ipa` 117808 du 117808 — all PRESENT-UNCHANGED.
Gone since TMPIMAGE13 (owner-cleaned/landed): zero `phase-health46`,
zero `phase-release24`. New at census snapshot: zero
`phase-hangsynth28` (briefed ACTIVE), zero `phase-health47`
(briefed ACTIVE), nonzero `phase-status32` 5913 (briefed ACTIVE).
Phase dirs excl. own 27 -> 28 (+1 net).
Depth≤2 nonzero total 7615140 -> 7621053 (+5913).
Arithmetic: 7621053-7615140=5913
Arithmetic: 28-27=1
DU nonzero total 1366762164 -> 1366768077 (+5913). All-phase du
total 1367084995 -> 1367090908 (+5913). Zero count 23 -> 23
(depth≤2; gone zero health46/release24, new zero
hangsynth28/health47; new nonzero status32). FD10/drivers2
du >> depth2 from deep trees below depth2. Churn during
census minute is volatile — snapshot only.
Arithmetic: 1366768077-1366762164=5913
Arithmetic: 1367090908-1367084995=5913

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 02:35:08.

| Dir | du -sb B | Depth≤2 B | Files | Deep | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 27643 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 17.858h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 941 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 19.362h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 5 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 17.862h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 0 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 6.873h) |
| tmp/phase-amssrecover | 0 | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth28 | 0 | 0 | 0 | 0 | 2026-12-12T02:34:54+02:00 | 2026-12-12T02:34:54+02:00 | ACTIVE (briefed in-flight; ZERO size) |
| tmp/phase-health47 | 0 | 0 | 0 | 0 | 2026-12-12T02:33:57+02:00 | 2026-12-12T02:33:57+02:00 | ACTIVE (briefed in-flight; ZERO size) |
| tmp/phase-heap2int | 0 | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 45 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-preinj | 0 | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status32 | 5913 | 5913 | 1 | 0 | 2026-12-12T02:34:11+02:00 | 2026-12-12T02:34:11+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-taswin | 0 | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 depth≤2, incl. 2 briefed-ACTIVE zero).
Nonzero depth≤2 total 7621053 B; nonzero `du -sb` total
1366768077 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367090908 B). Oldest dir mtime
is phase-drivers2 2026-12-11T19:05:26+02:00 (7.495h old);
every dir is <24h by both dir and newest measures, none
crosses cutoff 2026-12-11T02:35:08+02:00. All `du -sb` rc0,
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

Carried from TMPIMAGE13/TMPRECLAIM1, re-timed live at probe
02:35:08 (hours-to-crossing recomputed from guard crossing
minus probe; live newest+24h computed from live newest mtime).
Guard trio byte-identical + dir-mtime-identical + depth≤2-
identical + newest-identical to TMPIMAGE13 tokens
(untouched=True in census log); probe is BEFORE every
crossing, so verdict is HOLD, not STALE-SPEC, reclaimable
now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 17.858 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 19.362 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 17.862 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T02:35:08+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 17.858h), before
2026-12-12T21:56:52+02:00 (drivers2, 19.362h), and before
2026-12-12T20:26:51+02:00 (pack10, 17.862h). Live depth≤2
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
release24/hangsynth28/health47/assets26/status32/devsess2/
push111 unless superseded explicitly); G4 path ≠ tmp/stockxbl and
tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(drivers2 dir 19:05:26 but guard newest 21:56:52, ipa 19:42:46,
touch 19:50:13, then fd10/pack10 20:26) — re-census then.

## Harness / seed / cleanup

`scripts/test-tmpimage14.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7621053,
NONZERO_TOTAL_BYTES_DU 1366768077, ALL_PHASE_DU_TOTAL 1367090908,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304,
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 17.858/19.362/17.862, HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, ACTIVE dirname tokens tmp/phase-release24
tmp/phase-hangsynth28 tmp/phase-health47 tmp/phase-assets26
tmp/phase-status32 tmp/phase-devsess2 tmp/phase-push111
tmp/phase-tmpimage14 tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf, delta arithmetic
7621053-7615140=5913, 28-27=1,
1366768077-1366762164=5913, 1367090908-1367084995=5913,
REPORT ONLY);
live assert (`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage14-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage14/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage14-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage14-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage14-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage14-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage14.py`,
`logs/phase-tmpimage14-*.log`.
