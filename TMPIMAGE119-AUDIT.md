# TMPIMAGE119 audit — `tmp/phase-*` census #119 (REPORT ONLY)

Lane TMPIMAGE119. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage119/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage119-*.log`.
Harness: `scripts/test-tmpimage119.py`.

Sources read: `TMPIMAGE118-AUDIT.md` (27 dirs excl. own, 4 nonzero
7615140 B depth≤2 / 1366762164 B du at its snapshot, 23 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.543h /
drivers2 16.048h / pack10 14.547h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS116-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe this lane,
28846 B, logs 8, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage119-census.log` (probe
2026-12-12T05:56:11+02:00, cutoff 2026-12-11T05:56:11+02:00;
end listdir re-check in same log 2026-12-12T05:56:12+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status101 audit PRESENT 45560 logs 5 scratch ABSENT;
release99 audit ABSENT logs 0 scratch ABSENT;
hangsynth92 audit ABSENT logs 3 scratch ABSENT;
health129 audit PRESENT 19845 logs 18 scratch ABSENT;
assets116 audit PRESENT 28846 logs 8 scratch ABSENT;
stockready18 audit PRESENT 9370 logs 5 scratch ABSENT;
push192 audit ABSENT logs 0 scratch PRESENT;
tmpimage119 audit ABSENT logs 1 scratch PRESENT (own).
ACTIVE_NAMES phase-status101 phase-release99 phase-hangsynth92 phase-health129 phase-assets116 phase-stockready18 phase-push192 phase-tmpimage119.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
1 of 7 briefed excl. own (status101 no dir at snapshot;
release99 no dir at snapshot;
hangsynth92 no dir at snapshot;
health129 no dir at snapshot;
assets116 no dir at snapshot;
stockready18 no dir at snapshot;
push192 present 0 B).
Own `phase-tmpimage119` excluded from counts.
Churn TMPIMAGE118 probe (05:54:01) -> this probe scan (05:56:11):
`phase-push192` 0 B dir new vs TMPIMAGE118 census;
`phase-phoneready19` 0 B, `phase-shafix69` 0 B gone vs TMPIMAGE118 census;
guard trio + ipa + muperfect unchanged;
ASSETS116 audit PRESENT at probe (28846 B, logs 8, scratch ABSENT; sibling snapshot-or-absent).
Churn volatile during census minutes — snapshot only.
Endprobe churn 05:56:11 -> 05:56:12: no dir new/gone (26 -> 26 excl. own, listdir only);
sibling snapshots unchanged at endprobe (census log ENDSIBLING lines).

Disk watch: census-live DF_FREE_LIVE 8118411264 at probe
(census log). TMPIMAGE118 probe token 8119898112, ASSETS116 start token 8120250368, ASSETS116 end token 8120197120, TMPIMAGE117 probe token 8135680000 carried here in arithmetic.
Arithmetic: 8118411264-8119898112=-1486848
Arithmetic: 8118411264-8120250368=-1839104
Arithmetic: 8118411264-8120197120=-1785856
Arithmetic: 8118411264-8135680000=-17268736
Arithmetic: 8118411264-8139096064=-20684800
Arithmetic: 8118411264-8129691648=-11280384
Live free below TMPIMAGE118 probe by 1486848 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8118411264 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 26
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7615140
- NONZERO_TOTAL_BYTES_DU 1366762164
- ALL_PHASE_DU_TOTAL 1367084995
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8118411264

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-118 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage119` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status101/release99/hangsynth92/health129/assets116/stockready18/push192 + own — present as dir at snapshot: 1 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-status101/release99/hangsynth92/health129/assets116/stockready18 briefed ACTIVE this lane but no dir at snapshot).

## Delta vs TMPIMAGE118

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE118:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE118 census snapshot: `phase-phoneready19` 0, `phase-shafix69` 0.
New at census snapshot scan: `phase-push192` 0.
Changed: none among guard trio + ipa + muperfect (exact unchanged above).
Phase dirs excl. own 27 -> 26 (-1; +1 new -2 gone = -1; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7615140 -> 7615140 (0; gone nonzero -0,
new nonzero +0,
net 0).
Arithmetic: 7615140-7615140=0
Arithmetic: 1366762164-1366762164=0
Arithmetic: 1367084995-1367084995=0
Arithmetic: 26-27=-1
Arithmetic: 4-4=0
Arithmetic: 22-23=-1
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
DU nonzero total 1366762164 -> 1366762164 (0). All-phase du
total 1367084995 -> 1367084995 (0). Zero count 23 -> 22
(depth≤2; new zero push192, gone zero phoneready19/shafix69).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:56:11. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.011h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.507h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.223h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.511h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push192 | 0 | 0 | 0 | 2026-12-12T05:54:57+02:00 | 2026-12-12T05:54:57+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status101, tmp/phase-release99, tmp/phase-hangsynth92, tmp/phase-health129, tmp/phase-assets116, tmp/phase-stockready18 no dir at snapshot scan.
Endprobe churn: no dir change 26 -> 26 excl. own (listdir only); sibling snapshots unchanged.
ASSETS116 sibling audit PRESENT at probe (28846 B, logs 8, scratch ABSENT); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 26 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
1 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7615140 B; nonzero `du -sb` total
1366762164 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367084995 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (10.846h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.223h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.989h old); touch newest 2026-12-11T19:50:13+02:00 (10.100h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:56:11+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE118/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:56:11 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE118 tokens
(untouched vs TMPIMAGE118); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.507 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.011 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.511 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:56:11+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.507h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.011h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.511h). Live depth≤2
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
status101/release99/hangsynth92/health129/assets116/stockready18/push192/tmpimage119 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE118 hours 14.543/16.048/14.547 at
its probe, TMPIMAGE117 hours 14.620/16.125/14.624 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage119.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 26, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7615140,
NONZERO_TOTAL_BYTES_DU 1366762164, ALL_PHASE_DU_TOTAL 1367084995,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.507/16.011/14.511,
prior 14.543/16.048/14.547,
prior 14.620/16.125/14.624,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status101
tmp/phase-release99 tmp/phase-hangsynth92
tmp/phase-health129 tmp/phase-assets116
tmp/phase-stockready18 tmp/phase-push192
tmp/phase-tmpimage119 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/stockxbl/xbl.elf,
delta arithmetic 7615140-7615140=0,
1366762164-1366762164=0, 1367084995-1367084995=0,
26-27=-1, 4-4=0, 22-23=-1,
8118411264, 8119898112, 8120250368, 8120197120, 8135680000, 8139096064, 8129691648,
45560, 19845, 28846, 9370, -1486848, -1839104, -1785856, -17268736, -20684800, -11280384, 10.223, 10.100, 7.989, 10.846,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage119-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage119/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage119-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage119-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage119-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage119-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage119.py`,
`logs/phase-tmpimage119-*.log`.
