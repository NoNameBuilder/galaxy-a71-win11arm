# TMPIMAGE25 audit — `tmp/phase-*` census #25 (REPORT ONLY)

Lane TMPIMAGE25. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs). Scratch only
`tmp/phase-tmpimage25/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage25-*.log`. Harness:
`scripts/test-tmpimage25.py`.

Sources read: `TMPIMAGE24-AUDIT.md` (25 dirs excl. own, 4 nonzero
7615140 B depth≤2 / 1366762164 B du, 21 zero, stale 0, stockxbl
keeper 4194304 B; HOLD trio crossings 2026-12-12T20:26:37+02:00
fd10 / 2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00
pack10, 17.539/19.043/17.543h remaining then at its 02:54:17 probe,
conditional 1366644356 B), `ASSETS36-AUDIT.md` sibling snapshot-or-absent
(PRESENT at census probe below, scratch PRESENT; carried DF_FREE
9066606592 start / 9066258432 end, TMPIMAGE24 probe 8759058432,
ASSETS35 start 8766464000 / end 8766185472, no carried tokens used
live beyond arithmetic below), live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage25-census.log` (probe
2026-12-12T02:56:09+02:00, cutoff 2026-12-11T02:56:09+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
hangsynth35 audit ABSENT logs 1 scratch PRESENT;
push120 audit PRESENT 3808 B logs 3 scratch ABSENT;
release31 audit ABSENT logs 1 scratch ABSENT;
status40 audit ABSENT logs 1 scratch PRESENT;
phoneready3 audit PRESENT 6491 B logs 5 scratch ABSENT;
assets36 audit PRESENT 23819 B logs 3 scratch PRESENT;
health57 audit PRESENT 15637 B logs 19 scratch ABSENT;
tmpimage25 audit ABSENT logs 1 scratch PRESENT;
tmpimage24 audit PRESENT 16089 B logs 6 scratch ABSENT.
ACTIVE_NAMES phase-assets36 phase-hangsynth35 phase-health57
phase-phoneready3 phase-push120 phase-release31 phase-status40
phase-tmpimage25.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
3 of 7 briefed (tmp/phase-assets36 nonzero 3711 B ACTIVE,
tmp/phase-hangsynth35 zero ACTIVE, tmp/phase-status40 zero ACTIVE);
push120/release31/phoneready3/health57 no dir at snapshot (audits
present/absent as above). Own `phase-tmpimage25` excluded from counts.
Churn between lane-start listdir and census probe minutes:
`phase-assets36`, `phase-hangsynth35` seen at lane start still
present; `phase-status40`, `phase-health58`, `phase-push121`
appeared by probe (health58/push121 = next-lane dirs, not in briefed
ACTIVE set, classified ACTIVE-UNKNOWN/ZERO below).
Volatile — snapshot only.

Disk watch: census-live DF_FREE_LIVE 9066418176 at probe
(census log). TMPIMAGE24 probe token 8759058432 carried above;
ASSETS36 start token 9066606592 / end token 9066258432 carried below
in arithmetic; ASSETS35 start token 8766464000 carried below.
Arithmetic: 9066418176-8759058432=307359744
Arithmetic: 9066418176-9066606592=-188416
Arithmetic: 9066418176-9066258432=159744
Arithmetic: 9066418176-8766464000=299954176
Live free above TMPIMAGE24 probe by 307359744 B, below ASSETS36
start by 188416 B, above ASSETS36 end by 159744 B; DF volatile,
no per-lane attribution, re-measure live before any build.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7621401
- NONZERO_TOTAL_BYTES_DU 1366768425
- ALL_PHASE_DU_TOTAL 1367091256
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-24 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2, incl. briefed-ACTIVE zero dirs hangsynth35/status40).
`phase-*.txt` files and other non-dir `tmp/` entries excluded
from phase-* dir counts. Own scratch `phase-tmpimage25`
excluded. Deep = walk entry count below depth≤2 dirs
(indicator only).

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (hangsynth35/push120/release31/status40/
phoneready3/assets36/health57 + own — tmp/phase-hangsynth35,
tmp/phase-status40, tmp/phase-assets36 present at census snapshot,
others landed/no dir); STALE-CANDIDATE = not active/keeper AND
mtime older than 24h at probe (cutoff above; both dir mtime and
newest depth≤2 mtime checked, exact mtimes in table), EXCEPT
fd10/drivers2/pack10 use TMPRECLAIM1/TMPIMAGE24 guard times —
now < crossing = HOLD-not-stale (below), now past crossing +
untouched would be STALE-SPEC (below); KEEPER =
`tmp/stockxbl/xbl.elf` (below, never candidate); ZERO =
depth≤2 size 0. All other <24h dirs are ACTIVE-UNKNOWN,
conservatively not candidates this lane.

## Delta vs TMPIMAGE24

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659 du 929689528,
`tmp/phase-drivers2` 11997 du 430722241, `tmp/phase-pack10`
5816676 du 6232587, `tmp/phase-ipa` 117808 du 117808,
`tmp/phase-muperfect` 0 du 322831 — all PRESENT-UNCHANGED.
Gone since TMPIMAGE24: none (25 prior dirs all still present).
New at census snapshot: `phase-assets36` 3711 (ACTIVE),
`phase-hangsynth35` 0 (ACTIVE),
`phase-status40` 0 (ACTIVE), `phase-health58` 0 (ZERO),
`phase-push121` 2550 (ACTIVE-UNKNOWN).
Phase dirs excl. own 25 -> 30 (+5 net).
Depth≤2 nonzero total 7615140 -> 7621401 (+6261 = 3711+2550).
Arithmetic: 7621401-7615140=6261
Arithmetic: 30-25=5
Arithmetic: 6-4=2
Arithmetic: 24-21=3
DU nonzero total 1366762164 -> 1366768425 (+6261). All-phase du
total 1367084995 -> 1367091256 (+6261). Zero count 21 -> 24
(depth≤2; new zero hangsynth35/status40/health58, no removals).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Arithmetic: 1366768425-1366762164=6261
Arithmetic: 1367091256-1367084995=6261
Arithmetic: 1668659+11997+5816676+117808+3711+2550=7621401
Arithmetic: 929689528+430722241+6232587+117808+3711+2550=1366768425
Arithmetic: 1366768425+322831=1367091256

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 02:56:09.

| Dir | du -sb B | Depth≤2 B | Files | Deep | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---:|---|---|---|
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 27643 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 17.508h remaining) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 941 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 19.012h remaining) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 5 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 17.512h remaining) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 0 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 7.223h) |
| tmp/phase-assets36 | 3711 | 3711 | 1 | 0 | 2026-12-12T02:55:25+02:00 | 2026-12-12T02:55:25+02:00 | ACTIVE (briefed in-flight, <24h) |
| tmp/phase-push121 | 2550 | 2550 | 1 | 0 | 2026-12-12T02:56:08+02:00 | 2026-12-12T02:56:08+02:00 | ACTIVE-UNKNOWN (<24h, 0.000h) |
| tmp/phase-amssrecover | 0 | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth35 | 0 | 0 | 0 | 0 | 2026-12-12T02:55:46+02:00 | 2026-12-12T02:55:46+02:00 | ACTIVE ZERO (0.007h) |
| tmp/phase-health58 | 0 | 0 | 0 | 0 | 2026-12-12T02:55:57+02:00 | 2026-12-12T02:55:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 45 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-preinj | 0 | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status40 | 0 | 0 | 0 | 0 | 2026-12-12T02:55:53+02:00 | 2026-12-12T02:55:53+02:00 | ACTIVE ZERO (0.005h) |
| tmp/phase-taswin | 0 | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2, incl. 2 briefed-ACTIVE zero
hangsynth35/status40; assets36 briefed-ACTIVE nonzero).
Nonzero depth≤2 total 7621401 B; nonzero `du -sb` total
1366768425 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367091256 B). Oldest newest is
phase-ipa 2026-12-11T19:42:46+02:00 (7.223h old by newest);
drivers2 dir 2026-12-11T19:05:26+02:00 but newest 21:56:52;
every dir is <24h by both dir and newest measures, none crosses
cutoff 2026-12-11T02:56:09+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE24/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 02:56:09 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical + newest-identical to TMPIMAGE24 tokens
(untouched vs TMPIMAGE24); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 17.508 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 19.012 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 17.512 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T02:56:09+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 17.508h), before
2026-12-12T21:56:52+02:00 (drivers2, 19.012h), and before
2026-12-12T20:26:51+02:00 (pack10, 17.512h). Live depth≤2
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
hangsynth35/push120/release31/status40/phoneready3/assets36/
health57 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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

`scripts/test-tmpimage25.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7621401,
NONZERO_TOTAL_BYTES_DU 1366768425, ALL_PHASE_DU_TOTAL 1367091256,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 17.508/19.012/17.512, HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-hangsynth35 tmp/phase-push120
tmp/phase-release31 tmp/phase-status40 tmp/phase-phoneready3
tmp/phase-assets36 tmp/phase-health57 tmp/phase-tmpimage25
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10 tmp/phase-ipa
tmp/stockxbl/xbl.elf, delta arithmetic
7621401-7615140=6261, 1366768425-1366762164=6261,
1367091256-1367084995=6261, 30-25=5, 6-4=2, 24-21=3,
9066418176, 8759058432, 9066606592, 9066258432, 8766464000,
REPORT ONLY);
live assert (`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage25-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage25/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage25-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage25-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage25-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage25-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage25.py`,
`logs/phase-tmpimage25-*.log`.
