# TMPIMAGE118 audit — `tmp/phase-*` census #118 (REPORT ONLY)

Lane TMPIMAGE118. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage118/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage118-*.log`.
Harness: `scripts/test-tmpimage118.py`.

Sources read: `TMPIMAGE117-AUDIT.md` (30 dirs excl. own, 7 nonzero
7645572 B depth≤2 / 1366792596 B du at its snapshot, 23 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.620h /
drivers2 16.125h / pack10 14.624h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS115-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe this lane,
27334 B, logs 8, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage118-census.log` (probe
2026-12-12T05:54:01+02:00, cutoff 2026-12-11T05:54:01+02:00;
end listdir re-check in same log 2026-12-12T05:54:02+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status100 audit PRESENT 43872 logs 5 scratch ABSENT;
release97 audit PRESENT 28660 logs 5 scratch ABSENT;
hangsynth91 audit ABSENT logs 6 scratch ABSENT;
assets115 audit PRESENT 27334 logs 8 scratch ABSENT;
photorec17 audit PRESENT 12360 logs 5 scratch ABSENT;
push191 audit PRESENT 4346 logs 3 scratch ABSENT;
shafix69 audit PRESENT 4781 logs 3 scratch PRESENT;
tmpimage118 audit ABSENT logs 1 scratch PRESENT (own);
status99 audit PRESENT 42598 logs 5 scratch ABSENT;
release96 audit PRESENT 28462 logs 5 scratch ABSENT;
hangsynth90 audit ABSENT logs 5 scratch ABSENT;
assets114 audit PRESENT 26824 logs 8 scratch ABSENT;
tmpimage117 audit PRESENT 19446 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status100 phase-release97 phase-hangsynth91 phase-assets115 phase-photorec17 phase-push191 phase-shafix69 phase-tmpimage118.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
1 of 7 briefed excl. own (status100 no dir at snapshot;
release97 no dir at snapshot;
hangsynth91 no dir at snapshot;
assets115 no dir at snapshot;
photorec17 no dir at snapshot;
push191 no dir at snapshot;
shafix69 present 0 B).
Own `phase-tmpimage118` excluded from counts.
Churn TMPIMAGE117 probe (05:49:23) -> this probe scan (05:54:01):
`phase-phoneready19` 0 B, `phase-shafix69` 0 B dirs new vs TMPIMAGE117 census;
`phase-assets114` 3309 B, `phase-health126` 0 B, `phase-push191` 21672 B, `phase-release96` 5451 B, `phase-status100` 0 B gone vs TMPIMAGE117 census;
guard trio + ipa + muperfect unchanged;
ASSETS115 audit PRESENT at probe (27334 B, logs 8, scratch ABSENT; sibling snapshot-or-absent).
Churn volatile during census minutes — snapshot only.
Endprobe churn 05:54:01 -> 05:54:02: no dir new/gone (27 -> 27 excl. own, listdir only);
sibling snapshots unchanged at endprobe (census log ENDSIBLING lines).

Disk watch: census-live DF_FREE_LIVE 8119898112 at probe
(census log). TMPIMAGE117 probe token 8135680000, TMPIMAGE116 probe token 8139096064, ASSETS115 start token 8129691648 carried here in arithmetic.
Arithmetic: 8119898112-8135680000=-15781888
Arithmetic: 8119898112-8139096064=-19197952
Arithmetic: 8119898112-8129691648=-9793536
Live free below TMPIMAGE117 probe by 15781888 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8119898112 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 27
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7615140
- NONZERO_TOTAL_BYTES_DU 1366762164
- ALL_PHASE_DU_TOTAL 1367084995
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8119898112

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-117 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage118` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status100/release97/hangsynth91/assets115/photorec17/push191/shafix69 + own — present as dir at snapshot: 1 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-status100/release97/hangsynth91/assets115/photorec17/push191 briefed ACTIVE this lane but no dir at snapshot).

## Delta vs TMPIMAGE117

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE117:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE117 census snapshot: `phase-assets114` 3309, `phase-health126` 0, `phase-push191` 21672, `phase-release96` 5451, `phase-status100` 0.
New at census snapshot scan: `phase-phoneready19` 0, `phase-shafix69` 0.
Changed: none among guard trio + ipa + muperfect (exact unchanged above).
Phase dirs excl. own 30 -> 27 (-3; +2 new -5 gone = -3; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7645572 -> 7615140 (-30432; gone nonzero -30432,
new nonzero +0,
net -30432).
Arithmetic: 3309+5451=8760
Arithmetic: 8760+21672=30432
Arithmetic: 7615140-7645572=-30432
Arithmetic: 1366762164-1366792596=-30432
Arithmetic: 1367084995-1367115427=-30432
Arithmetic: 27-30=-3
Arithmetic: 4-7=-3
Arithmetic: 23-23=0
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
DU nonzero total 1366792596 -> 1366762164 (-30432). All-phase du
total 1367115427 -> 1367084995 (-30432). Zero count 23 -> 23
(depth≤2; new zero phoneready19/shafix69, gone zero health126/status100, gone nonzero assets114/push191/release96).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:54:01. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.048h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.543h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.187h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.547h remaining) |
| tmp/phase-phoneready19 | 0 | 0 | 0 | 2026-12-12T05:54:01+02:00 | 2026-12-12T05:54:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-shafix69 | 0 | 0 | 0 | 2026-12-12T05:53:10+02:00 | 2026-12-12T05:53:10+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status100, tmp/phase-release97, tmp/phase-hangsynth91, tmp/phase-assets115, tmp/phase-photorec17, tmp/phase-push191 no dir at snapshot scan.
Endprobe churn: no dir change 27 -> 27 excl. own (listdir only); sibling snapshots unchanged.
ASSETS115 sibling audit PRESENT at probe (27334 B, logs 8, scratch ABSENT); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 27 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
1 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7615140 B; nonzero `du -sb` total
1366762164 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367084995 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (10.810h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.187h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.952h old); touch newest 2026-12-11T19:50:13+02:00 (10.063h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:54:01+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE117/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:54:01 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE117 tokens
(untouched vs TMPIMAGE117); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.543 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.048 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.547 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:54:01+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.543h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.048h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.547h). Live depth≤2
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
status100/release97/hangsynth91/assets115/photorec17/push191/shafix69/tmpimage118 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE117 hours 14.620/16.125/14.624 at
its probe, TMPIMAGE116 hours 14.660/16.164/14.664 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage118.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 27, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7615140,
NONZERO_TOTAL_BYTES_DU 1366762164, ALL_PHASE_DU_TOTAL 1367084995,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.543/16.048/14.547,
prior 14.620/16.125/14.624,
prior 14.660/16.164/14.664,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status100
tmp/phase-release97 tmp/phase-hangsynth91
tmp/phase-assets115 tmp/phase-photorec17
tmp/phase-push191 tmp/phase-shafix69
tmp/phase-tmpimage118 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/stockxbl/xbl.elf,
delta arithmetic 7615140-7645572=-30432,
1366762164-1366792596=-30432, 1367084995-1367115427=-30432,
27-30=-3, 4-7=-3, 23-23=0,
3309+5451=8760, 8760+21672=30432,
8119898112, 8135680000, 8139096064, 8129691648,
43872, 28660, 27334, 12360, 4346, 4781, 42598, 28462, 26824, 19446, 3309, 21672, 5451, 8760, 30432, -30432, -15781888, -19197952, -9793536, 10.187, 10.063, 7.952, 10.810,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage118-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage118/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage118-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage118-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage118-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage118-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage118.py`,
`logs/phase-tmpimage118-*.log`.
