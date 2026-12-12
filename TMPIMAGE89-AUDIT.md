# TMPIMAGE89 audit — `tmp/phase-*` census #89 (REPORT ONLY)

Lane TMPIMAGE89. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage89/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage89-*.log`. Harness:
`scripts/test-tmpimage89.py`.

Sources read: `TMPIMAGE88-AUDIT.md` (29 dirs excl. own, 4 nonzero
7615140 B depth≤2 / 1366762164 B du at its snapshot, 25 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.431h /
drivers2 16.935h / pack10 15.435h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS91-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 17277 B,
logs 8, scratch ABSENT).
Primary evidence: `logs/phase-tmpimage89-census.log` (probe
2026-12-12T05:03:00+02:00, cutoff 2026-12-11T05:03:00+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status81 audit ABSENT logs 1 scratch PRESENT;
release74 audit ABSENT logs 1 scratch PRESENT;
hangsynth72 audit ABSENT logs 5 scratch ABSENT;
health102 audit ABSENT logs 14 scratch PRESENT;
assets91 audit PRESENT 17277 logs 8 scratch ABSENT;
stockready12 audit PRESENT 8274 logs 5 scratch ABSENT;
push174 audit PRESENT 4040 logs 3 scratch ABSENT;
tmpimage89 audit ABSENT logs 1 scratch PRESENT;
tmpimage88 audit PRESENT 18467 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status81 phase-release74
phase-hangsynth72 phase-health102 phase-assets91
phase-stockready12 phase-push174 phase-tmpimage89.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
3 of 7 briefed excl. own (status81 0 ACTIVE briefed;
release74 3585 ACTIVE briefed; health102 0 ACTIVE briefed;
hangsynth72 no dir at snapshot; assets91 no dir at snapshot;
stockready12 no dir at snapshot; push174 no dir at snapshot;
audits present for assets91/stockready12/push174/tmpimage88, absent for
status81/release74/hangsynth72/health102/tmpimage89, as above).
Own `phase-tmpimage89` excluded from counts.
Churn TMPIMAGE88 probe (05:00:46) -> this probe (05:03:00):
`phase-hangsynth72` 0 B dir gone;
`phase-phoneready13` 0 B dir gone;
`phase-push174` 0 B dir gone;
`phase-status80` 0 B dir gone;
new `phase-assets92` 2709 B (not briefed);
new `phase-health102` 0 B (ACTIVE briefed);
new `phase-release74` 3585 B (ACTIVE briefed);
new `phase-status81` 0 B (ACTIVE briefed).
Churn volatile during census minutes — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8288337920 at probe
(census log). TMPIMAGE88 probe token 8294342656, TMPIMAGE87 probe token 8302305280, TMPIMAGE86 probe token 8309407744, TMPIMAGE85 probe token 8316211200, TMPIMAGE84 probe token 8326676480, TMPIMAGE83 probe token 8327221248, TMPIMAGE82 probe token 8334594048, ASSETS90 start token 8302419968, ASSETS90 end token 8302047232, ASSETS91 start token 8293601280, ASSETS91 end token 8260710400 carried here in arithmetic (older tokens in TMPIMAGE88).
Arithmetic: 8288337920-8294342656=-6004736
Arithmetic: 8288337920-8302305280=-13967360
Arithmetic: 8288337920-8309407744=-21069824
Arithmetic: 8288337920-8316211200=-27873280
Arithmetic: 8288337920-8326676480=-38338560
Arithmetic: 8288337920-8327221248=-38883328
Arithmetic: 8288337920-8334594048=-46256128
Arithmetic: 8288337920-8302419968=-14082048
Arithmetic: 8288337920-8302047232=-13709312
Arithmetic: 8288337920-8293601280=-5263360
Arithmetic: 8288337920-8260710400=27627520
Live free below TMPIMAGE88 probe by 6004736 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8288337920 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7621434
- NONZERO_TOTAL_BYTES_DU 1366768458
- ALL_PHASE_DU_TOTAL 1367091289
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-88 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2 and briefed `phase-status81`/`phase-health102` 0). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage89` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status81/release74/hangsynth72/health102/assets91/stockready12/push174 + own — present as dir at snapshot: status81 0, release74 3585, health102 0);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-assets92,
not briefed ACTIVE this lane; hangsynth72/phoneready13/push174/status80
gone vs TMPIMAGE88, assets92/health102/release74/status81 new).

## Delta vs TMPIMAGE88

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE88:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE88 snapshot: `tmp/phase-hangsynth72` 0,
`tmp/phase-phoneready13` 0, `tmp/phase-push174` 0,
`tmp/phase-status80` 0.
New at census snapshot: `phase-assets92` 2709,
`phase-health102` 0 (ACTIVE briefed),
`phase-release74` 3585 (ACTIVE briefed),
`phase-status81` 0 (ACTIVE briefed).
Phase dirs excl. own 29 -> 29 (+0; -4 gone +4 new = +0).
Depth≤2 nonzero total 7615140 -> 7621434 (+6294; gone four all 0,
new assets92 +2709, new release74 +3585, new two zero 0,
net +6294).
Arithmetic: 2709+3585=6294
Arithmetic: 7621434-7615140=6294
Arithmetic: 1366768458-1366762164=6294
Arithmetic: 1367091289-1367084995=6294
Arithmetic: 29-29=0
Arithmetic: 6-4=2
Arithmetic: 23-25=-2
Arithmetic: 2709+11997+1668659+117808+5816676+3585=7621434
Arithmetic: 2709+430722241+929689528+117808+6232587+3585=1366768458
Arithmetic: 1366768458+322831=1367091289
DU nonzero total 1366762164 -> 1366768458 (+6294). All-phase du
total 1367084995 -> 1367091289 (+6294). Zero count 25 -> 23
(depth≤2; gone zero hangsynth72/phoneready13/push174/status80,
new zero health102/status81, new nonzero assets92/release74).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:03:00. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets92 | 2709 | 2709 | 1 | 2026-12-12T05:02:58+02:00 | 2026-12-12T05:02:58+02:00 | ACTIVE-UNKNOWN (<24h, 0.001h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.898h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.394h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health102 | 0 | 0 | 0 | 2026-12-12T05:02:04+02:00 | 2026-12-12T05:02:04+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.337h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.398h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-release74 | 3585 | 3585 | 1 | 2026-12-12T05:02:32+02:00 | 2026-12-12T05:02:32+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status81 | 0 | 0 | 0 | 2026-12-12T05:02:09+02:00 | 2026-12-12T05:02:09+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
status81/release74/health102 at snapshot).
Nonzero depth≤2 total 7621434 B; nonzero `du -sb` total
1366768458 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367091289 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.337h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.102h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:03:00+02:00. All `du -sb` rc0, no
timeout/partial (DU_PARTIALS [] in census log).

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

Carried from TMPIMAGE88/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:03:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE88 tokens
(untouched vs TMPIMAGE88); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.394 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.898 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.398 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:03:00+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.394h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.898h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.398h). Live depth≤2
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
status81/release74/hangsynth72/health102/assets91/stockready12/push174/tmpimage89 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE88 hours 15.431/16.935/15.435 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage89.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7621434,
NONZERO_TOTAL_BYTES_DU 1366768458, ALL_PHASE_DU_TOTAL 1367091289,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.394/16.898/15.398,
prior 15.431/16.935/15.435,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status81
tmp/phase-release74 tmp/phase-hangsynth72
tmp/phase-health102 tmp/phase-assets91
tmp/phase-stockready12 tmp/phase-push174
tmp/phase-tmpimage89 tmp/phase-tmpimage88
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets92 tmp/phase-status80
tmp/stockxbl/xbl.elf,
delta arithmetic 7621434-7615140=6294,
1366768458-1366762164=6294, 1367091289-1367084995=6294,
29-29=0, 6-4=2, 23-25=-2,
2709+3585=6294,
8288337920, 8294342656, 8302305280, 8309407744, 8316211200, 8326676480, 8327221248, 8334594048, 8302419968, 8302047232, 8293601280, 8260710400,
17277, 8274, 4040, 18467, 2709, 3585, 6294, 9.337, 7.102,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage89-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage89/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage89-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage89-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage89-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage89-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage89.py`,
`logs/phase-tmpimage89-*.log`.
