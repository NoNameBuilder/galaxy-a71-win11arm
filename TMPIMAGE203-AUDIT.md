# TMPIMAGE203 audit — `tmp/phase-*` census #203 (REPORT ONLY)

Lane TMPIMAGE203. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage203/` (census script, removed
at end, verified absent; project scratch ABSENT at endprobe).
Logs: `logs/phase-tmpimage203-*.log`.
Harness: `scripts/test-tmpimage203.py`.

Sources read: `TMPIMAGE202-AUDIT.md` (30 dirs excl. own, 7 nonzero
 7674899 B depth≤2 / 1366821923 B du, 23 zero, stale 0,
 stockxbl keeper 4194304 B; HOLD trio fd10 12.083h /
 drivers2 13.588h / pack10 12.087h remaining then at
 2026-12-12T08:21:37+02:00 probe, crossings TODAY
 2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
 drivers2 / 2026-12-12T20:26:51+02:00 pack10,
 conditional 1366644356 B), `ASSETS196-AUDIT.md` sibling
 snapshot-or-absent (PRESENT at probe 21916 B, logs 9, scratch ABSENT, PRESENT at endprobe 21916 B, logs 9, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage203-census.log` (probe
 2026-12-12T08:23:03+02:00, cutoff 2026-12-11T08:23:03+02:00;
 end listdir re-check in same log 2026-12-12T08:23:04+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count):
status157 audit ABSENT logs 1 scratch PRESENT;
release172 audit PRESENT 30876 logs 3 scratch ABSENT;
hangsynth143 audit ABSENT logs 5 scratch ABSENT;
health190 audit ABSENT logs 0 scratch ABSENT;
assets196 audit PRESENT 21916 logs 9 scratch ABSENT;
pitgate32 audit PRESENT 8760 logs 6 scratch ABSENT;
push249 audit ABSENT logs 2 scratch PRESENT;
tmpimage203 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status157 phase-release172 phase-hangsynth143 phase-health190 phase-assets196 phase-pitgate32 phase-push249 phase-tmpimage203.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 2 of 7 briefed slots excl. own (status157/push249 present; release172/hangsynth143/health190/assets196/pitgate32 no dir at snapshot).
Own `phase-tmpimage203` excluded from counts.
Churn TMPIMAGE202 probe (08:21:37) -> this probe scan (08:23:03):
`phase-assets195`, `phase-hangsynth143`, `phase-status156`, `phase-stocksess35` dirs gone vs TMPIMAGE202 census;
`phase-push249`, `phase-status157` dirs new at census snapshot vs TMPIMAGE202 census;
guard trio + ipa + muperfect unchanged;
ASSETS196 audit PRESENT at probe (21916 B, logs 9, scratch ABSENT) and at endprobe (21916 B, logs 9, scratch ABSENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 08:23:03 -> 08:23:04: dir list 28 -> 28 excl. own (+0, listdir only, no sizes);
sibling snapshots probe vs endprobe identical except push249 logs 2 -> 3.
Endprobe siblings: status157 ABSENT logs 1; release172 PRESENT 30876 logs 3; hangsynth143 ABSENT logs 5; health190 ABSENT logs 0; assets196 PRESENT 21916 logs 9; pitgate32 PRESENT 8760 logs 6; push249 ABSENT logs 3; tmpimage203 ABSENT logs 1.

Disk watch: census-live DF_FREE_LIVE 7609696256 at probe
(census log). TMPIMAGE202 probe token 7616290816, TMPIMAGE201 probe token 7625621504, TMPIMAGE200 probe token 7628812288, TMPIMAGE199 probe token 7632617472, TMPIMAGE198 probe token 7644282880, TMPIMAGE197 probe token 7643394048, TMPIMAGE196 probe token 7655653376, TMPIMAGE195 probe token 7659597824, TMPIMAGE194 probe token 7668420608, TMPIMAGE193 probe token 7670980608, TMPIMAGE192 probe token 7678676992, TMPIMAGE191 probe token 7659601920, TMPIMAGE190 probe token 7688757248, TMPIMAGE189 probe token 7702106112, TMPIMAGE188 probe token 7712190464, TMPIMAGE187 probe token 7719309312, TMPIMAGE186 probe token 7721402368, TMPIMAGE185 probe token 7729848320, TMPIMAGE184 probe token 7729963008, TMPIMAGE183 probe token 7738093568, TMPIMAGE182 probe token 7739711488, TMPIMAGE181 probe token 7757783040, TMPIMAGE180 probe token 7763193856 carried here in arithmetic.
Arithmetic: 7609696256-7616290816=-6594560
Arithmetic: 7609696256-7625621504=-15925248
Arithmetic: 7609696256-7628812288=-19116032
Arithmetic: 7609696256-7632617472=-22921216
Arithmetic: 7609696256-7644282880=-34586624
Arithmetic: 7609696256-7643394048=-33697792
Arithmetic: 7609696256-7655653376=-45957120
Arithmetic: 7609696256-7659597824=-49901568
Arithmetic: 7609696256-7668420608=-58724352
Arithmetic: 7609696256-7670980608=-61284352
Arithmetic: 7609696256-7678676992=-68980736
Arithmetic: 7609696256-7659601920=-49905664
Arithmetic: 7609696256-7688757248=-79060992
Arithmetic: 7609696256-7702106112=-92409856
Arithmetic: 7609696256-7712190464=-102494208
Arithmetic: 7609696256-7719309312=-109613056
Arithmetic: 7609696256-7721402368=-111706112
Arithmetic: 7609696256-7729848320=-120152064
Arithmetic: 7609696256-7729963008=-120266752
Arithmetic: 7609696256-7738093568=-128397312
Arithmetic: 7609696256-7739711488=-130015232
Arithmetic: 7609696256-7757783040=-148086784
Arithmetic: 7609696256-7763193856=-153497600
Live free vs TMPIMAGE202 probe by -6594560 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7609696256 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7615140
- NONZERO_TOTAL_BYTES_DU 1366762164
- ALL_PHASE_DU_TOTAL 1367084995
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7609696256

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-202 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2, and briefed present push249/status157 zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage203` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status157/release172/hangsynth143/health190/assets196/pitgate32/push249 + own — status157/push249 present, release172/hangsynth143/health190/assets196/pitgate32 no dir at snapshot);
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

## Delta vs TMPIMAGE202

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE202:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE202 census scan: `phase-assets195`, `phase-hangsynth143`, `phase-status156`, `phase-stocksess35`.
New at census snapshot scan: `phase-push249`, `phase-status157`.
Changed continuing: guard/ipa/muperfect delta 0; no continuing nonzero dir size changed.
Phase dirs excl. own 30 -> 28 (-2; +2 new (push249, status157) -4 gone (assets195, hangsynth143, status156, stocksess35) = -2; scan snapshot 28, endprobe 28).
Depth≤2 nonzero total 7674899 -> 7615140 (-59759; gone nonzero -59759,
new nonzero +0 (push249, status157 zero),
changed continuing +0,
gone zero -1 dirs (phase-stocksess35),
new zero +2 dirs (phase-push249, phase-status157),
guard/ipa/muperfect delta 0,
net -59759).
Arithmetic: 7615140-7674899=-59759
Arithmetic: 1366762164-1366821923=-59759
Arithmetic: 1367084995-1367144754=-59759
Arithmetic: 28-30=-2
Arithmetic: 4-7=-3
Arithmetic: 24-23=1
Arithmetic: 7674899-59759=7615140
Arithmetic: 3371+49647+6741=59759
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
DU nonzero total 1366821923 -> 1366762164 (-59759). All-phase du
total 1367144754 -> 1367084995 (-59759). Zero count 23 -> 24
(depth≤2; gone zero stocksess35, new zero push249/status157, gone nonzero assets195/hangsynth143/status156).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS196 audit PRESENT at probe and at endprobe, scratch ABSENT at both census snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 08:23:03. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.116h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.184h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.485h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.733h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.421h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.564h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.059h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.391h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.391h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.390h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.390h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.671h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.384h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.385h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.383h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.063h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.037h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.935h) |
| tmp/phase-push249 | 0 | 0 | 0 | 2026-12-12T08:21:48+02:00 | 2026-12-12T08:21:48+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.021h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.335h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.335h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.335h) |
| tmp/phase-status157 | 0 | 0 | 0 | 2026-12-12T08:22:52+02:00 | 2026-12-12T08:22:52+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.003h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.334h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.547h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.935h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.035h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.345h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release172 tmp/phase-hangsynth143 tmp/phase-health190 tmp/phase-assets196 tmp/phase-pitgate32 no dir at snapshot scan.
Endprobe churn: +0 28 -> 28 excl. own (listdir only); sibling snapshots probe vs endprobe identical except push249 logs 2 -> 3.
ASSETS196 sibling audit PRESENT at probe and at endprobe (21916 B, logs 9, scratch ABSENT at both census snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 2 of 7 briefed slots excl. own at snapshot scan; endprobe 28 excl. own).
Nonzero depth≤2 total 7615140 B; nonzero `du -sb` total
 1366762164 B (fd10 + drivers2 deep trees dominate; muperfect
 du 322831 below depth2 excluded from nonzero-depth2 total —
 incl. it all-phase du total 1367084995 B). Oldest dir is
 phase-drivers2 2026-12-11T19:05:26+02:00 (13.294h old);
 oldest depth≤2 newest
 (excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.671h old);
 drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
 (10.436h old); touch newest 2026-12-11T19:50:13+02:00 (12.547h old);
 every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:23:03+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE202/TMPIMAGE201/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:23:03+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE202 tokens
(untouched vs TMPIMAGE202); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.059 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.564 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.063 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:23:03+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.059h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.564h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.063h remaining). Live depth≤2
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
status157/release172/hangsynth143/health190/assets196/pitgate32/push249/tmpimage203 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE202 hours 12.083/13.588/12.087 at its probe, TMPIMAGE201 hours 12.110/13.614/12.114, TMPIMAGE200 hours 12.138/13.642/12.142, TMPIMAGE199 hours 12.159/13.663/12.163, TMPIMAGE198 hours 12.183/13.688/12.187, TMPIMAGE197 hours 12.212/13.716/12.216, TMPIMAGE196 hours 12.245/13.749/12.249, TMPIMAGE195 hours 12.282/13.786/12.286, TMPIMAGE194 hours 12.323/13.827/12.327, TMPIMAGE193 hours 12.354/13.858/12.358, TMPIMAGE192 hours 12.405/13.909/12.409, TMPIMAGE191 hours 12.441/13.945/12.445, TMPIMAGE190 hours 12.464/13.969/12.468, TMPIMAGE189 hours 12.499/14.003/12.502, TMPIMAGE188 hours 12.540/14.044/12.544, TMPIMAGE187 hours 12.565/14.069/12.569, TMPIMAGE186 hours 12.606/14.110/12.610, TMPIMAGE185 hours 12.631/14.135/12.635, TMPIMAGE184 hours 12.668/14.172/12.672, TMPIMAGE183 hours 12.696/14.200/12.700 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage203.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7615140,
NONZERO_TOTAL_BYTES_DU 1366762164, ALL_PHASE_DU_TOTAL 1367084995,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.059/13.564/12.063,
prior 12.083/13.588/12.087,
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
ACTIVE dirname tokens tmp/phase-status157
tmp/phase-release172 tmp/phase-hangsynth143
tmp/phase-health190 tmp/phase-assets196
tmp/phase-pitgate32 tmp/phase-push249
tmp/phase-tmpimage203
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-status157 tmp/phase-push249
tmp/phase-assets195 tmp/phase-hangsynth143 tmp/phase-status156 tmp/phase-stocksess35
tmp/stockxbl/xbl.elf,
delta arithmetic 7615140-7674899=-59759,
1366762164-1366821923=-59759, 1367084995-1367144754=-59759,
28-30=-2, 4-7=-3, 24-23=1,
7609696256, 7616290816, 7625621504, 7628812288, 7632617472, 7644282880, 7643394048, 7655653376, 7659597824, 7668420608, 7670980608, 7678676992, 7659601920, 7688757248, 7702106112, 7712190464, 7719309312, 7721402368, 7729848320, 7729963008, 7738093568, 7739711488, 7757783040, 7763193856,
-6594560, -59759,
13.294, 12.671, 12.547, 10.436,
21916, 30876, 8760,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage203-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage203/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage203-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage203-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage203-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage203-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage203.py`,
`logs/phase-tmpimage203-*.log`.
