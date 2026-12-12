# TMPIMAGE22 audit — `tmp/phase-*` census #22 (REPORT ONLY)

Lane TMPIMAGE22. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs). Scratch only
`tmp/phase-tmpimage22/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage22-*.log`. Harness:
`scripts/test-tmpimage22.py`.

Sources read: `TMPIMAGE21-AUDIT.md` (27 dirs excl. own, 4 nonzero
7615140 B depth≤2 / 1366762164 B du, 23 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio crossings 2026-12-12T20:26:37+02:00
fd10 / 2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00
pack10, 17.646/19.150/17.650h remaining then at its 02:47:50 probe,
conditional 1366644356 B), `ASSETS33-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, scratch ABSENT;
carried DF_FREE 8779636736 start / 8778788864 end, ASSETS32 start
8791994368 / end 8782139392, TMPIMAGE21 probe 8778186752, no carried
tokens used live), live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage22-census.log` (probe
2026-12-12T02:49:51+02:00, cutoff 2026-12-11T02:49:51+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
health53 audit PRESENT 17536 B logs 18 scratch ABSENT;
assets33 audit PRESENT 18823 B logs 8 scratch ABSENT;
status37 audit PRESENT 43151 B logs 1 scratch PRESENT;
hangsynth33 audit ABSENT logs 0 scratch ABSENT;
release29 audit PRESENT 33944 B logs 3 scratch ABSENT;
phoneready2 audit ABSENT logs 0 scratch ABSENT;
push117 audit ABSENT logs 3 scratch PRESENT;
tmpimage22 audit ABSENT logs 1 scratch PRESENT;
tmpimage21 audit PRESENT 16587 B logs 6 scratch ABSENT.
ACTIVE_NAMES phase-health53 phase-assets33 phase-status37
phase-hangsynth33 phase-release29 phase-phoneready2 phase-push117
phase-tmpimage22.
Only phase-status37 (zero) and phase-push117 (zero) present as
briefed-ACTIVE phase-* dirs at census snapshot (2 of 7 briefed;
health53/assets33/release29 audits landed, scratch cleaned, no dir;
hangsynth33/phoneready2 no dir). Own `phase-tmpimage22`
excluded from counts.
Churn inside census minutes: at lane-start listdir (02:49:02)
phase-status37/phase-push117 present, phase-assets34 absent;
phase-assets34 (mtime 2026-12-12T02:49:50+02:00, 3688 B) appeared
during census before the 02:49:51 probe; status37 audit landed
while its scratch still present at probe. Volatile — snapshot only.

Disk dip watch: census-live DF_FREE_LIVE 8778788864 at probe
(census log; equals ASSETS33 end token). TMPIMAGE21 probe token
8778186752 carried above; ASSETS33 start token 8779636736 carried
above; ASSETS32 start token 8791994368 carried above; ASSETS32 end
token 8782139392 carried above.
Arithmetic: 8778788864-8778186752=602112
Arithmetic: 8778788864-8779636736=-847872
Arithmetic: 8778788864-8791994368=-13205504
Arithmetic: 8778788864-8782139392=-3350528
Live free above TMPIMAGE21 probe by 602112 B and below ASSETS33
start by 847872 B; DF volatile, no per-lane attribution,
re-measure live before any build.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7618828
- NONZERO_TOTAL_BYTES_DU 1366765852
- ALL_PHASE_DU_TOTAL 1367088683
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-21 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2, incl. briefed-ACTIVE zero dirs status37/push117).
`phase-*.txt` files and other non-dir `tmp/` entries excluded
from phase-* dir counts. Own scratch `phase-tmpimage22`
excluded. Deep = walk entry count below depth≤2 dirs
(indicator only).

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (health53/assets33/status37/hangsynth33/
release29/phoneready2/push117 + own — only status37/push117
present as phase-* dir at census snapshot, both zero;
health53/assets33/release29 landed-cleaned);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table), EXCEPT fd10/drivers2/
pack10 use TMPRECLAIM1/TMPIMAGE21 guard times — now < crossing
= HOLD-not-stale (below), now past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf` (below,
never candidate); ZERO = depth≤2 size 0. All other <24h dirs
are ACTIVE-UNKNOWN, conservatively not candidates this lane.

## Delta vs TMPIMAGE21

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659 du 929689528,
`tmp/phase-drivers2` 11997 du 430722241, `tmp/phase-pack10`
5816676 du 6232587, `tmp/phase-ipa` 117808 du 117808,
`tmp/phase-muperfect` 0 du 322831 — all PRESENT-UNCHANGED.
Gone since TMPIMAGE21 (owner-cleaned/landed, both zero):
`phase-health53` 0, `phase-push116` 0.
New at census snapshot: `phase-assets34` 3688 (ACTIVE-UNKNOWN,
appeared 02:49:50 during census, unbriefed at lane start),
`phase-status37` 0 (briefed ACTIVE), `phase-push117` 0
(briefed ACTIVE).
Phase dirs excl. own 27 -> 28 (+1 net).
Depth≤2 nonzero total 7615140 -> 7618828 (+3688).
Arithmetic: 7618828-7615140=3688
Arithmetic: 3688-0=3688
Arithmetic: 28-27=1
Arithmetic: 5-4=1
Arithmetic: 23-23=0
DU nonzero total 1366762164 -> 1366765852 (+3688). All-phase du
total 1367084995 -> 1367088683 (+3688). Zero count 23 -> 23
(depth≤2; gone zero health53/push116, new zero status37/push117).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Arithmetic: 1366765852-1366762164=3688
Arithmetic: 1367088683-1367084995=3688
Arithmetic: 1668659+11997+5816676+117808+3688=7618828
Arithmetic: 929689528+430722241+6232587+117808+3688=1366765852
Arithmetic: 1366765852+322831=1367088683

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 02:49:51.

| Dir | du -sb B | Depth≤2 B | Files | Deep | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 27643 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 17.613h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 941 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 19.117h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 5 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 17.617h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 0 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 7.118h) |
| tmp/phase-assets34 | 3688 | 3688 | 1 | 0 | 2026-12-12T02:49:50+02:00 | 2026-12-12T02:49:50+02:00 | ACTIVE-UNKNOWN (<24h, 0.000h, appeared during census) |
| tmp/phase-status37 | 0 | 0 | 0 | 0 | 2026-12-12T02:48:28+02:00 | 2026-12-12T02:48:28+02:00 | ACTIVE (briefed in-flight, zero) |
| tmp/phase-push117 | 0 | 0 | 0 | 0 | 2026-12-12T02:48:50+02:00 | 2026-12-12T02:48:50+02:00 | ACTIVE (briefed in-flight, zero) |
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

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 depth≤2, incl. 2 briefed-ACTIVE zero
status37/push117).
Nonzero depth≤2 total 7618828 B; nonzero `du -sb` total
1366765852 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367088683 B). Oldest dir mtime
is phase-drivers2 2026-12-11T19:05:26+02:00 (7.749h old);
every dir is <24h by both dir and newest measures, none
crosses cutoff 2026-12-11T02:49:51+02:00. All `du -sb` rc0,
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

Carried from TMPIMAGE21/TMPRECLAIM1, re-timed live at probe
02:49:51 (hours-to-crossing recomputed from guard crossing
minus probe; live newest+24h computed from live newest mtime).
Guard trio byte-identical + dir-mtime-identical + depth≤2-
identical + newest-identical to TMPIMAGE21 tokens
(untouched vs TMPIMAGE21); probe is BEFORE every
crossing, so verdict is HOLD, not STALE-SPEC, reclaimable
now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 17.613 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 19.117 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 17.617 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T02:49:51+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 17.613h), before
2026-12-12T21:56:52+02:00 (drivers2, 19.117h), and before
2026-12-12T20:26:51+02:00 (pack10, 17.617h). Live depth≤2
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
health53/assets33/status37/hangsynth33/release29/phoneready2/
push117/assets34 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
winhostspec 21:20) — re-census then.

## Harness / seed / cleanup

`scripts/test-tmpimage22.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7618828,
NONZERO_TOTAL_BYTES_DU 1366765852, ALL_PHASE_DU_TOTAL 1367088683,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 17.613/19.117/17.617, HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-health53 tmp/phase-assets33
tmp/phase-status37 tmp/phase-hangsynth33 tmp/phase-release29
tmp/phase-phoneready2 tmp/phase-push117 tmp/phase-tmpimage22
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10 tmp/phase-ipa
tmp/phase-assets34 tmp/phase-status37 tmp/phase-push117
tmp/stockxbl/xbl.elf, delta arithmetic
7618828-7615140=3688, 28-27=1, 5-4=1, 23-23=0,
1366765852-1366762164=3688, 1367088683-1367084995=3688,
8778788864, 8778186752, 8779636736, 8791994368, 8782139392,
REPORT ONLY);
live assert (`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage22-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage22/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage22-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage22-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage22-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage22-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage22.py`,
`logs/phase-tmpimage22-*.log`.
