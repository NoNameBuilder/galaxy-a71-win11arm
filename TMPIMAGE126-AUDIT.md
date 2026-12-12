# TMPIMAGE126 audit — `tmp/phase-*` census #126 (REPORT ONLY)

Lane TMPIMAGE126. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage126/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage126-*.log`.
Harness: `scripts/test-tmpimage126.py`.

Sources read: `TMPIMAGE125-AUDIT.md` (30 dirs excl. own, 7 nonzero
7683635 B depth≤2 / 1366830659 B du at its snapshot, 23 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.331h /
drivers2 15.836h / pack10 14.335h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS122-AUDIT.md` sibling
snapshot-or-absent (PRESENT 35888 B at census probe this lane,
logs 8 at probe, scratch ABSENT at probe scan; see below).
Primary evidence: `logs/phase-tmpimage126-census.log` (probe
2026-12-12T06:08:00+02:00, cutoff 2026-12-11T06:08:00+02:00;
end listdir re-check in same log 2026-12-12T06:08:01+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status105 audit PRESENT 49923 logs 2 scratch PRESENT;
release103 audit PRESENT 28334 logs 5 scratch ABSENT;
hangsynth97 audit ABSENT logs 2 scratch PRESENT;
health133 audit ABSENT logs 14 scratch PRESENT;
assets122 audit PRESENT 35888 logs 8 scratch ABSENT;
stocksess20 audit PRESENT 13762 logs 5 scratch ABSENT;
push196 audit ABSENT logs 3 scratch PRESENT;
tmpimage126 audit ABSENT logs 1 scratch PRESENT (own).
ACTIVE_NAMES phase-status105 phase-release103 phase-hangsynth97 phase-health133 phase-assets122 phase-stocksess20 phase-push196 phase-tmpimage126.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed excl. own (status105 present 0 B;
release103 no dir at snapshot;
hangsynth97 present 0 B;
health133 present 63497 B;
assets122 no dir at snapshot;
stocksess20 no dir at snapshot;
push196 present 5797 B).
Own `phase-tmpimage126` excluded from counts.
Churn TMPIMAGE125 probe (06:06:44) -> this probe scan (06:08:00):
`phase-hangsynth97` 0 B, `phase-health133` 63497 B dirs new vs TMPIMAGE125 census;
`phase-assets122` 2609 B, `phase-health132` 61730 B, `phase-release103` 0 B gone vs TMPIMAGE125 census;
`phase-push196` 4156 -> 5797 B changed (+1641);
guard trio + ipa + muperfect unchanged;
ASSETS122 audit PRESENT 35888 at probe (logs 8 at probe, scratch ABSENT at scan; sibling snapshot-or-absent, may churn after).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:08:00 -> 06:08:01: no dir new/gone (29 -> 29 excl. own, listdir only);
sibling snapshots unchanged at endprobe (census log ENDSIBLING lines).

Disk watch: census-live DF_FREE_LIVE 8082350080 at probe
(census log). TMPIMAGE125 probe token 8081694720, TMPIMAGE124 probe token 8093765632, TMPIMAGE123 probe token 8096612352, TMPIMAGE122 probe token 8106909696, TMPIMAGE121 probe token 8102637568, TMPIMAGE120 probe token 8110161920, ASSETS118 start token 8110493696, ASSETS118 end token 8109654016, TMPIMAGE119 probe token 8118411264, ASSETS117 start token 8114003968, ASSETS117 end token 8113778688, ASSETS120 start token 8099696640, ASSETS120 end token 8097738752, ASSETS121 start token 8090972160, ASSETS121 end token 8092643328, ASSETS122 start token 8083636224, ASSETS122 end token 8082812928 carried here in arithmetic.
Arithmetic: 8082350080-8081694720=655360
Arithmetic: 8082350080-8093765632=-11415552
Arithmetic: 8082350080-8096612352=-14262272
Arithmetic: 8082350080-8106909696=-24559616
Arithmetic: 8082350080-8102637568=-20287488
Arithmetic: 8082350080-8110161920=-27811840
Arithmetic: 8082350080-8110493696=-28143616
Arithmetic: 8082350080-8109654016=-27303936
Arithmetic: 8082350080-8118411264=-36061184
Arithmetic: 8082350080-8114003968=-31653888
Arithmetic: 8082350080-8113778688=-31428608
Arithmetic: 8082350080-8099696640=-17346560
Arithmetic: 8082350080-8097738752=-15388672
8082350080-8090972160=-8622080
8082350080-8092643328=-10293248
8082350080-8083636224=-1286144
8082350080-8082812928=-462848
Live free above TMPIMAGE125 probe by 655360 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8082350080 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7684434
- NONZERO_TOTAL_BYTES_DU 1366831458
- ALL_PHASE_DU_TOTAL 1367154289
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8082350080

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-125 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts (this probe: phase-flash-pit.txt, phase-mcfgint-validate.txt, phase-push42-tree.txt). Own scratch `phase-tmpimage126` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status105/release103/hangsynth97/health133/assets122/stocksess20/push196 + own — present as dir at snapshot: 4 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-status105/hangsynth97/health133/push196 briefed ACTIVE and present; phase-release103/assets122/stocksess20 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE125

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE125:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE125 census snapshot: `phase-assets122` 2609, `phase-health132` 61730, `phase-release103` 0.
New at census snapshot scan: `phase-hangsynth97` 0, `phase-health133` 63497.
Changed: `phase-push196` 4156 -> 5797 (+1641); none among retained zero dirs except new dirs.
Phase dirs excl. own 30 -> 29 (-1; +2 new -3 gone = -1; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7683635 -> 7684434 (+799; gone nonzero -64339,
new nonzero +63497, changed +1641,
net +799).
Arithmetic: 7684434-7683635=799
Arithmetic: 1366831458-1366830659=799
Arithmetic: 1367154289-1367153490=799
Arithmetic: 29-30=-1
Arithmetic: 6-7=-1
Arithmetic: 23-23=0
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 2609+61730+4156=68495
Arithmetic: 63497+5797=69294
Arithmetic: 0+0+0=0
Arithmetic: 5797-4156=1641
Arithmetic: 63497-61730=1767
Arithmetic: -2609-61730+63497+1641=799
Arithmetic: 49923-49557=366
DU nonzero total 1366830659 -> 1366831458 (+799). All-phase du
total 1367153490 -> 1367154289 (+799). Zero count 23 -> 23
(depth≤2; new zero hangsynth97, gone zero release103, gone nonzero assets122/health132, new nonzero health133, push196 changed nonzero).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:08:00. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.814h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.310h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth97 | 0 | 0 | 0 | 2026-12-12T06:06:45+02:00 | 2026-12-12T06:06:45+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-health133 | 63497 | 63497 | 24 | 2026-12-12T06:07:50+02:00 | 2026-12-12T06:07:50+02:00 | ACTIVE (briefed) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.420h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.314h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push196 | 5797 | 5797 | 3 | 2026-12-12T06:06:49+02:00 | 2026-12-12T06:06:49+02:00 | ACTIVE (briefed) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status105 | 0 | 0 | 0 | 2026-12-12T06:05:14+02:00 | 2026-12-12T06:05:14+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release103, tmp/phase-assets122, tmp/phase-stocksess20 no dir at snapshot scan.
Endprobe churn: no dir new/gone 29 -> 29 excl. own (listdir only); sibling snapshots unchanged.
ASSETS122 sibling audit PRESENT 35888 at probe (logs 8 at probe / 8 at endprobe, scratch ABSENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
4 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7684434 B; nonzero `du -sb` total
1366831458 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367154289 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.043h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.420h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.186h old); touch newest 2026-12-11T19:50:13+02:00 (10.297h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:08:00+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE125/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 06:08:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE125 tokens
(untouched vs TMPIMAGE125); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.310 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.814 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.314 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:08:00+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.310h), before
2026-12-12T21:56:52+02:00 (drivers2, 15.814h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.314h). Live depth≤2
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
status105/release103/hangsynth97/health133/assets122/stocksess20/push196/tmpimage126 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE125 hours 14.331/15.836/14.335 at
its probe, TMPIMAGE124 hours 14.375/15.879/14.379 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage126.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7684434,
NONZERO_TOTAL_BYTES_DU 1366831458, ALL_PHASE_DU_TOTAL 1367154289,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.310/15.814/14.314,
prior 14.331/15.836/14.335,
prior 14.375/15.879/14.379,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status105
tmp/phase-release103 tmp/phase-hangsynth97
tmp/phase-health133 tmp/phase-assets122
tmp/phase-stocksess20 tmp/phase-push196
tmp/phase-tmpimage126 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health132 tmp/stockxbl/xbl.elf,
delta arithmetic 7684434-7683635=799,
1366831458-1366830659=799, 1367154289-1367153490=799,
29-30=-1, 6-7=-1, 23-23=0,
8082350080, 8081694720, 8093765632, 8096612352, 8106909696, 8102637568, 8110161920, 8110493696, 8109654016, 8118411264, 8114003968, 8113778688, 8099696640, 8097738752, 8090972160, 8092643328, 8083636224, 8082812928,
49557, 23841, 35177, 9759, 2609, 61730, 4156, 68495, 63497, 5797, 69294, 1641, 1767, 799, 366, 655360, -11415552, -14262272, -24559616, -20287488, -27811840, -28143616, -27303936, -36061184, -31653888, -31428608, -17346560, -15388672, -8622080, -10293248, -1286144, -462848, 10.420, 10.297, 8.186, 11.043,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage126-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage126/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage126-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage126-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage126-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage126-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage126.py`,
`logs/phase-tmpimage126-*.log`.
