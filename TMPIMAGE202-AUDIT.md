# TMPIMAGE202 audit — `tmp/phase-*` census #202 (REPORT ONLY)

Lane TMPIMAGE202. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage202/` (census script, removed
at end, verified absent; project scratch ABSENT at endprobe).
Logs: `logs/phase-tmpimage202-*.log`.
Harness: `scripts/test-tmpimage202.py`.

Sources read: `TMPIMAGE201-AUDIT.md` (30 dirs excl. own, 6 nonzero
 7619398 B depth≤2 / 1366766422 B du, 24 zero, stale 0,
 stockxbl keeper 4194304 B; HOLD trio fd10 12.110h /
 drivers2 13.614h / pack10 12.114h remaining then at
 2026-12-12T08:20:01+02:00 probe, crossings TODAY
 2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
 drivers2 / 2026-12-12T20:26:51+02:00 pack10,
 conditional 1366644356 B), `ASSETS195-AUDIT.md` sibling
 snapshot-or-absent (PRESENT at probe 22370 B, logs 3, scratch PRESENT, PRESENT at endprobe 22370 B, logs 5, scratch PRESENT; see below).
Primary evidence: `logs/phase-tmpimage202-census.log` (probe
 2026-12-12T08:21:37+02:00, cutoff 2026-12-11T08:21:37+02:00;
 end listdir re-check in same log 2026-12-12T08:21:38+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count):
status156 audit ABSENT logs 1 scratch PRESENT;
release172 audit ABSENT logs 0 scratch ABSENT;
hangsynth143 audit ABSENT logs 1 scratch PRESENT;
health189 audit ABSENT logs 0 scratch ABSENT;
assets195 audit PRESENT 22370 logs 3 scratch PRESENT;
stocksess35 audit PRESENT 13435 logs 2 scratch PRESENT;
push248 audit PRESENT 4507 logs 5 scratch ABSENT;
tmpimage202 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status156 phase-release172 phase-hangsynth143 phase-health189 phase-assets195 phase-stocksess35 phase-push248 phase-tmpimage202.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 4 of 7 briefed slots excl. own (status156/hangsynth143/assets195/stocksess35 present; release172/health189/push248 no dir at snapshot).
Own `phase-tmpimage202` excluded from counts.
Churn TMPIMAGE201 probe (08:20:01) -> this probe scan (08:21:37):
`phase-assets194`, `phase-health188`, `phase-push248`, `phase-release171` dirs gone vs TMPIMAGE201 census;
`phase-assets195`, `phase-hangsynth143`, `phase-status156`, `phase-stocksess35` dirs new at census snapshot vs TMPIMAGE201 census;
guard trio + ipa + muperfect unchanged;
ASSETS195 audit PRESENT at probe (22370 B, logs 3, scratch PRESENT) and at endprobe (22370 B, logs 5, scratch PRESENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 08:21:37 -> 08:21:38: dir list 30 -> 30 excl. own (+0, listdir only, no sizes);
sibling snapshots probe vs endprobe identical except assets195 logs 3 -> 5.
Endprobe siblings: status156 ABSENT logs 1; release172 ABSENT logs 0; hangsynth143 ABSENT logs 1; health189 ABSENT logs 0; assets195 PRESENT 22370 logs 5; stocksess35 PRESENT 13435 logs 2; push248 PRESENT 4507 logs 5; tmpimage202 ABSENT logs 1.

Disk watch: census-live DF_FREE_LIVE 7616290816 at probe
(census log). TMPIMAGE201 probe token 7625621504, TMPIMAGE200 probe token 7628812288, TMPIMAGE199 probe token 7632617472, TMPIMAGE198 probe token 7644282880, TMPIMAGE197 probe token 7643394048, TMPIMAGE196 probe token 7655653376, TMPIMAGE195 probe token 7659597824, TMPIMAGE194 probe token 7668420608, TMPIMAGE193 probe token 7670980608, TMPIMAGE192 probe token 7678676992, TMPIMAGE191 probe token 7659601920, TMPIMAGE190 probe token 7688757248, TMPIMAGE189 probe token 7702106112, TMPIMAGE188 probe token 7712190464, TMPIMAGE187 probe token 7719309312, TMPIMAGE186 probe token 7721402368, TMPIMAGE185 probe token 7729848320, TMPIMAGE184 probe token 7729963008, TMPIMAGE183 probe token 7738093568, TMPIMAGE182 probe token 7739711488, TMPIMAGE181 probe token 7757783040, TMPIMAGE180 probe token 7763193856 carried here in arithmetic.
Arithmetic: 7616290816-7625621504=-9330688
Arithmetic: 7616290816-7628812288=-12521472
Arithmetic: 7616290816-7632617472=-16326656
Arithmetic: 7616290816-7644282880=-27992064
Arithmetic: 7616290816-7643394048=-27103232
Arithmetic: 7616290816-7655653376=-39362560
Arithmetic: 7616290816-7659597824=-43307008
Arithmetic: 7616290816-7668420608=-52129792
Arithmetic: 7616290816-7670980608=-54689792
Arithmetic: 7616290816-7678676992=-62386176
Arithmetic: 7616290816-7659601920=-43311104
Arithmetic: 7616290816-7688757248=-72466432
Arithmetic: 7616290816-7702106112=-85815296
Arithmetic: 7616290816-7712190464=-95899648
Arithmetic: 7616290816-7719309312=-103018496
Arithmetic: 7616290816-7721402368=-105111552
Arithmetic: 7616290816-7729848320=-113557504
Arithmetic: 7616290816-7729963008=-113672192
Arithmetic: 7616290816-7738093568=-121802752
Arithmetic: 7616290816-7739711488=-123420672
Arithmetic: 7616290816-7757783040=-141492224
Arithmetic: 7616290816-7763193856=-146903040
Live free vs TMPIMAGE201 probe by -9330688 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7616290816 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7674899
- NONZERO_TOTAL_BYTES_DU 1366821923
- ALL_PHASE_DU_TOTAL 1367144754
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7616290816

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-201 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2, and briefed present stocksess35 zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage202` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status156/release172/hangsynth143/health189/assets195/stocksess35/push248 + own — status156/hangsynth143/assets195/stocksess35 present, release172/health189/push248 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa).

## Delta vs TMPIMAGE201

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE201:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE201 census scan: `phase-assets194`, `phase-health188`, `phase-push248`, `phase-release171`.
New at census snapshot scan: `phase-assets195`, `phase-hangsynth143`, `phase-status156`, `phase-stocksess35`.
Changed continuing: guard/ipa/muperfect delta 0; no continuing nonzero dir size changed.
Phase dirs excl. own 30 -> 30 (+0; +4 new (assets195, hangsynth143, status156, stocksess35) -4 gone (assets194, health188, push248, release171) = 0; scan snapshot 30, endprobe 30).
Depth≤2 nonzero total 7619398 -> 7674899 (+55501; gone nonzero -4258,
new nonzero +59759 (3371+49647+6741 (phase-assets195, phase-hangsynth143, phase-status156)),
changed continuing +0,
gone zero -2 dirs (phase-health188, phase-release171),
new zero +1 dirs (phase-stocksess35),
guard/ipa/muperfect delta 0,
net +55501).
Arithmetic: 7674899-7619398=55501
Arithmetic: 1366821923-1366766422=55501
Arithmetic: 1367144754-1367089253=55501
Arithmetic: 30-30=0
Arithmetic: 7-6=1
Arithmetic: 23-24=-1
Arithmetic: 7619398+55501=7674899
Arithmetic: 3371+49647+6741=59759
Arithmetic: 59759-4258=55501
Arithmetic: 11997+1668659+117808+5816676+3371+49647+6741=7674899
Arithmetic: 430722241+929689528+117808+6232587+3371+49647+6741=1366821923
Arithmetic: 1366821923+322831=1367144754
DU nonzero total 1366766422 -> 1366821923 (+55501). All-phase du
total 1367089253 -> 1367144754 (+55501). Zero count 24 -> 23
(depth≤2; gone zero health188/release171, new zero stocksess35, new nonzero assets195/hangsynth143/status156, gone nonzero assets194/push248).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS195 audit PRESENT at probe and at endprobe, scratch PRESENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 08:21:37. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.092h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.160h) |
| tmp/phase-assets195 | 3371 | 3371 | 1 | 2026-12-12T08:20:50+02:00 | 2026-12-12T08:20:50+02:00 | ACTIVE briefed (<24h, 0.013h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.461h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.709h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.397h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.588h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.083h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.367h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.367h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.366h) |
| tmp/phase-hangsynth143 | 49647 | 49647 | 1 | 2026-12-12T08:21:36+02:00 | 2026-12-12T08:21:36+02:00 | ACTIVE briefed (<24h, 0.000h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.366h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.647h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.360h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.361h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.359h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.087h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.013h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.911h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.311h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.311h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.311h) |
| tmp/phase-status156 | 6741 | 6741 | 1 | 2026-12-12T08:20:32+02:00 | 2026-12-12T08:20:32+02:00 | ACTIVE briefed (<24h, 0.018h) |
| tmp/phase-stocksess35 | 0 | 0 | 0 | 2026-12-12T08:21:01+02:00 | 2026-12-12T08:21:01+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.010h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.310h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.523h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.911h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.011h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.321h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release172 tmp/phase-health189 tmp/phase-push248 no dir at snapshot scan.
Endprobe churn: +0 30 -> 30 excl. own (listdir only); sibling snapshots probe vs endprobe identical except assets195 logs 3 -> 5.
ASSETS195 sibling audit PRESENT at probe and at endprobe (22370 B, logs 3 -> 5, scratch PRESENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
 4 of 7 briefed slots excl. own at snapshot scan; endprobe 30 excl. own).
Nonzero depth≤2 total 7674899 B; nonzero `du -sb` total
 1366821923 B (fd10 + drivers2 deep trees dominate; muperfect
 du 322831 below depth2 excluded from nonzero-depth2 total —
 incl. it all-phase du total 1367144754 B). Oldest dir is
 phase-drivers2 2026-12-11T19:05:26+02:00 (13.270h old);
 oldest depth≤2 newest
 (excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.647h old);
 drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
 (10.412h old); touch newest 2026-12-11T19:50:13+02:00 (12.523h old);
 every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:21:37+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE201/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:21:37+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE201 tokens
(untouched vs TMPIMAGE201); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.083 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.588 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.087 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:21:37+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.083h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.588h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.087h remaining). Live depth≤2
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
status156/release172/hangsynth143/health189/assets195/stocksess35/push248/tmpimage202 unless superseded explicitly); G4 path ≠ tmp/stockxbl
and tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.
Token: reclaim-after-crossings+G1..G6

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(ipa 19:42:46, touch 19:50:13, then fd10 guard 20:26:37,
checkfix 20:39:06, winhostspec 21:20:57, drivers2 guard 21:56:52) —
re-census then. Prior TMPIMAGE201 hours 12.110/13.614/12.114 at its probe, TMPIMAGE200 hours 12.138/13.642/12.142, TMPIMAGE199 hours 12.159/13.663/12.163, TMPIMAGE198 hours 12.183/13.688/12.187, TMPIMAGE197 hours 12.212/13.716/12.216, TMPIMAGE196 hours 12.245/13.749/12.249, TMPIMAGE195 hours 12.282/13.786/12.286, TMPIMAGE194 hours 12.323/13.827/12.327, TMPIMAGE193 hours 12.354/13.858/12.358, TMPIMAGE192 hours 12.405/13.909/12.409, TMPIMAGE191 hours 12.441/13.945/12.445, TMPIMAGE190 hours 12.464/13.969/12.468, TMPIMAGE189 hours 12.499/14.003/12.502, TMPIMAGE188 hours 12.540/14.044/12.544, TMPIMAGE187 hours 12.565/14.069/12.569, TMPIMAGE186 hours 12.606/14.110/12.610, TMPIMAGE185 hours 12.631/14.135/12.635, TMPIMAGE184 hours 12.668/14.172/12.672, TMPIMAGE183 hours 12.696/14.200/12.700 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage202.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7674899,
NONZERO_TOTAL_BYTES_DU 1366821923, ALL_PHASE_DU_TOTAL 1367144754,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.083/13.588/12.087,
prior 12.110/13.614/12.114,
prior 12.138/13.642/12.142,
prior 12.159/13.663/12.163,
prior 12.183/13.688/12.187,
prior 12.212/13.716/12.216,
prior 12.245/13.749/12.249,
prior 12.282/13.786/12.286,
prior 12.323/13.827/12.327,
prior 12.354/13.858/12.358,
prior 12.405/13.909/12.409,
prior 12.441/13.945/12.445,
prior 12.464/13.969/12.468,
prior 12.499/14.003/12.502,
prior 12.540/14.044/12.544,
prior 12.565/14.069/12.569,
prior 12.606/14.110/12.610,
prior 12.631/14.135/12.635,
prior 12.668/14.172/12.672,
prior 12.696/14.200/12.700,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status156
tmp/phase-release172 tmp/phase-hangsynth143
tmp/phase-health189 tmp/phase-assets195
tmp/phase-stocksess35 tmp/phase-push248
tmp/phase-tmpimage202
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets195 tmp/phase-hangsynth143 tmp/phase-status156 tmp/phase-stocksess35
tmp/phase-assets194 tmp/phase-health188 tmp/phase-push248 tmp/phase-release171
tmp/stockxbl/xbl.elf,
delta arithmetic 7674899-7619398=55501,
1366821923-1366766422=55501, 1367144754-1367089253=55501,
30-30=0, 7-6=1, 23-24=-1,
7616290816, 7625621504, 7628812288, 7632617472, 7644282880, 7643394048, 7655653376, 7659597824, 7668420608, 7670980608, 7678676992, 7659601920, 7688757248, 7702106112, 7712190464, 7719309312, 7721402368, 7729848320, 7729963008, 7738093568, 7739711488, 7757783040, 7763193856,
-9330688, 55501,
13.270, 12.647, 12.523, 10.412,
22370, 13435, 4507,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage202-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage202/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage202-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage202-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage202-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage202-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage202.py`,
`logs/phase-tmpimage202-*.log`.
