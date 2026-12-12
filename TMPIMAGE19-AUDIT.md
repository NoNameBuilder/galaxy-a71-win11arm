# TMPIMAGE19 audit — `tmp/phase-*` census #19 (REPORT ONLY)

Lane TMPIMAGE19. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs). Scratch only
`tmp/phase-tmpimage19/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage19-*.log`. Harness:
`scripts/test-tmpimage19.py`.

Sources read: `TMPIMAGE18-AUDIT.md` (28 dirs excl. own, 5 nonzero
7618662 B depth≤2 / 1366765686 B du, 23 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio crossings 2026-12-12T20:26:37+02:00
fd10 / 2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00
pack10, 17.752/19.257/17.756h remaining then at its 02:41:28 probe,
conditional 1366644356 B), `ASSETS30-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 17885 B;
carried DF_FREE 8794882048 start / 8793686016 end there,
ASSETS29 end 8406749184, no carried tokens used live),
live `tmp/` listdir + census log. Primary
evidence: `logs/phase-tmpimage19-census.log` (probe
2026-12-12T02:43:33+02:00, cutoff 2026-12-11T02:43:33+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
release27 audit PRESENT 32876 B logs 6 scratch ABSENT;
push114 audit PRESENT 6630 B logs 8 scratch ABSENT;
status35 audit PRESENT 36865 B logs 6 scratch ABSENT;
health51 audit PRESENT 12009 B logs 18 scratch ABSENT;
assets30 audit PRESENT 17885 B logs 8 scratch ABSENT;
hangsynth31 audit PRESENT 37240 B logs 1 scratch PRESENT;
guide43 audit ABSENT logs 0 scratch ABSENT;
tmpimage19 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-release27 phase-push114 phase-status35
phase-health51 phase-assets30 phase-hangsynth31 phase-guide43
phase-tmpimage19.
Only phase-hangsynth31 present as
briefed-ACTIVE phase-* dir at census snapshot (1 of 7 briefed;
release27/push114/status35/health51/assets30 audits landed,
scratch cleaned, no dir; guide43 no dir yet). Own `phase-tmpimage19`
excluded from counts.
Churn inside census minute: assets31 dir appeared 02:43:29
during probe window (snapshot only); phase-status35 dir seen
02:41:51 pre-census, absent at probe (owner-cleaned).

Disk dip watch: census-live DF_FREE_LIVE 8795750400 at probe
(census log). ASSETS30 start token 8794882048 carried above;
ASSETS29 end 8406749184 carried above.
Arithmetic: 8795750400-8794882048=868352
Arithmetic: 8795750400-8800714752=-4964352
Arithmetic: 8795750400-8406749184=389001216
Arithmetic: 8795750400-8427274240=368476160
Arithmetic: 8795750400-8488845312=306905088
Arithmetic: 8795750400-7441920000=1353830400
Live free near TMPIMAGE18 8800714752 (-4964352 B) and above
ASSETS30 start by 868352 B; DF volatile,
no per-lane attribution, re-measure live before any build.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 27
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7642486
- NONZERO_TOTAL_BYTES_DU 1366789510
- ALL_PHASE_DU_TOTAL 1367112341
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-18 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2, no briefed-ACTIVE zero dir present at snapshot,
briefed-ACTIVE hangsynth31 is nonzero). `phase-*.txt` files
and other non-dir `tmp/` entries excluded from phase-* dir counts.
Own scratch `phase-tmpimage19` excluded. Deep = walk entry count
below depth≤2 dirs (indicator only).

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (release27/push114/status35/health51/
assets30/hangsynth31/guide43 + own — only hangsynth31 present
as phase-* dir at census snapshot; release27/push114/status35/
health51/assets30 landed-cleaned, guide43 no dir);
STALE-CANDIDATE =
not active/keeper AND mtime older than 24h at probe (cutoff
above; both dir mtime and newest depth≤2 mtime checked, exact
mtimes in table), EXCEPT fd10/drivers2/pack10 use TMPRECLAIM1/
TMPIMAGE18 guard times — now < crossing = HOLD-not-stale (below),
now past crossing + untouched would be STALE-SPEC (below);
KEEPER = `tmp/stockxbl/xbl.elf` (below, never candidate);
ZERO = depth≤2 size 0. All other <24h dirs are ACTIVE-UNKNOWN,
conservatively not candidates this lane.

## Delta vs TMPIMAGE18

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659 du 929689528,
`tmp/phase-drivers2` 11997 du 430722241, `tmp/phase-pack10`
5816676 du 6232587, `tmp/phase-ipa` 117808 du 117808,
`tmp/phase-muperfect` 0 du 322831 — all PRESENT-UNCHANGED.
Gone since TMPIMAGE18 (owner-cleaned/landed): nonzero
`phase-push114` 3522, zero `phase-release27`, zero
`phase-health51`.
New at census snapshot: nonzero `phase-hangsynth31` 27346
(briefed ACTIVE), zero `phase-assets31` (not briefed, appeared
during census).
Phase dirs excl. own 28 -> 27 (-1 net).
Depth≤2 nonzero total 7618662 -> 7642486 (+23824).
Arithmetic: 7642486-7618662=23824
Arithmetic: 27346-3522=23824
Arithmetic: 27-28=-1
Arithmetic: 5-5=0
Arithmetic: 22-23=-1
DU nonzero total 1366765686 -> 1366789510 (+23824). All-phase du
total 1367088517 -> 1367112341 (+23824). Zero count 23 -> 22
(depth≤2; gone zero health51/release27, new zero assets31;
gone nonzero push114, new nonzero hangsynth31). FD10/drivers2
du >> depth2 from deep trees below depth2. Churn during census
minute is volatile — snapshot only.
Arithmetic: 1366789510-1366765686=23824
Arithmetic: 1367112341-1367088517=23824
Arithmetic: -3522+27346=23824

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 02:43:33.

| Dir | du -sb B | Depth≤2 B | Files | Deep | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 27643 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 17.718h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 941 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 19.222h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 5 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 17.722h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 0 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 7.013h) |
| tmp/phase-hangsynth31 | 27346 | 27346 | 1 | 0 | 2026-12-12T02:43:30+02:00 | 2026-12-12T02:43:30+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-amssrecover | 0 | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets31 | 0 | 0 | 0 | 0 | 2026-12-12T02:43:29+02:00 | 2026-12-12T02:43:29+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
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

Totals: PHASE_DIRS_EXCL_OWN 27 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 22 depth≤2, incl. 0 briefed-ACTIVE zero).
Nonzero depth≤2 total 7642486 B; nonzero `du -sb` total
1366789510 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367112341 B). Oldest dir mtime
is phase-drivers2 2026-12-11T19:05:26+02:00 (7.635h old);
every dir is <24h by both dir and newest measures, none
crosses cutoff 2026-12-11T02:43:33+02:00. All `du -sb` rc0,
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

Carried from TMPIMAGE18/TMPRECLAIM1, re-timed live at probe
02:43:33 (hours-to-crossing recomputed from guard crossing
minus probe; live newest+24h computed from live newest mtime).
Guard trio byte-identical + dir-mtime-identical + depth≤2-
identical + newest-identical to TMPIMAGE18 tokens
(untouched=True in census log); probe is BEFORE every
crossing, so verdict is HOLD, not STALE-SPEC, reclaimable
now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 17.718 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 19.222 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 17.722 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T02:43:33+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 17.718h), before
2026-12-12T21:56:52+02:00 (drivers2, 19.222h), and before
2026-12-12T20:26:51+02:00 (pack10, 17.722h). Live depth≤2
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
matches no active lane (briefed set then-current, not release27/
push114/status35/health51/assets30/hangsynth31/guide43
unless superseded explicitly); G4 path ≠ tmp/stockxbl and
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

`scripts/test-tmpimage19.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 27, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7642486,
NONZERO_TOTAL_BYTES_DU 1366789510, ALL_PHASE_DU_TOTAL 1367112341,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 17.718/19.222/17.722, HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, ACTIVE dirname tokens tmp/phase-release27
tmp/phase-push114 tmp/phase-status35 tmp/phase-health51
tmp/phase-assets30 tmp/phase-hangsynth31 tmp/phase-guide43
tmp/phase-tmpimage19 tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-muperfect
tmp/phase-assets31 tmp/phase-hangsynth31
tmp/stockxbl/xbl.elf, delta arithmetic
7642486-7618662=23824, 27346-3522=23824, 27-28=-1,
1366789510-1366765686=23824, 1367112341-1367088517=23824,
8795750400, 8794882048, 8406749184, REPORT ONLY);
live assert (`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage19-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage19/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage19-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage19-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage19-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage19-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage19.py`,
`logs/phase-tmpimage19-*.log`.
