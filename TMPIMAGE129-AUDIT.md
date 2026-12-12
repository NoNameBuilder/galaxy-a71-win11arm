# TMPIMAGE129 audit — `tmp/phase-*` census #129 (REPORT ONLY)

Lane TMPIMAGE129. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage129/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage129-*.log`.
Harness: `scripts/test-tmpimage129.py`.

Sources read: `TMPIMAGE128-AUDIT.md` (29 dirs excl. own, 5 nonzero
7708426 B depth≤2 / 1366855450 B du at its snapshot, 24 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.257h /
drivers2 15.762h / pack10 14.261h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS126-AUDIT.md` sibling
snapshot-or-absent (PRESENT 36114 B at census probe this lane,
logs 4 at probe, scratch PRESENT at probe; see below).
Primary evidence: `logs/phase-tmpimage129-census.log` (probe
2026-12-12T06:13:44+02:00, cutoff 2026-12-11T06:13:44+02:00;
end listdir re-check in same log 2026-12-12T06:13:44+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status107 audit PRESENT 47117 logs 5 scratch ABSENT;
release106 audit PRESENT 27701 logs 1 scratch PRESENT;
hangsynth99 audit ABSENT logs 5 scratch ABSENT;
health134 audit PRESENT 24112 logs 16 scratch PRESENT;
assets126 audit PRESENT 36114 logs 4 scratch PRESENT;
phoneready21 audit PRESENT 9563 logs 6 scratch ABSENT;
push199 audit ABSENT logs 1 scratch PRESENT;
tmpimage129 audit ABSENT logs 1 scratch PRESENT (own).
ACTIVE_NAMES phase-status107 phase-release106 phase-hangsynth99 phase-health134 phase-assets126 phase-phoneready21 phase-push199 phase-tmpimage129.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed excl. own (status107 no dir at snapshot;
release106 present 4506 B;
hangsynth99 no dir at snapshot;
health134 present 24111 B;
assets126 present 33016 B;
phoneready21 no dir at snapshot;
push199 present 5286 B).
Own `phase-tmpimage129` excluded from counts.
Churn TMPIMAGE128 probe (06:11:10) -> this probe scan (06:13:44):
`phase-assets126` 33016 B, `phase-health134` 24111 B, `phase-push199` 5286 B, `phase-release106` 4506 B dirs new vs TMPIMAGE128 census;
`phase-photorec19` 0 B, `phase-push198` 0 B, `phase-release105` 0 B, `phase-shafix70` 93286 B gone vs TMPIMAGE128 census;
guard trio + ipa + muperfect unchanged;
ASSETS126 audit PRESENT 36114 at probe (logs 4 at probe, scratch PRESENT at scan; sibling snapshot-or-absent, may churn after).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:13:44 -> 06:13:44: no dir new/gone (29 -> 29 excl. own, listdir only);
sibling snapshots unchanged at endprobe (census log ENDSIBLING lines).

Disk watch: census-live DF_FREE_LIVE 8061521920 at probe
(census log). TMPIMAGE128 probe token 8076046336, TMPIMAGE127 probe token 8074383360, TMPIMAGE126 probe token 8082350080, TMPIMAGE125 probe token 8081694720, TMPIMAGE124 probe token 8093765632, TMPIMAGE123 probe token 8096612352, TMPIMAGE122 probe token 8106909696, TMPIMAGE121 probe token 8102637568, TMPIMAGE120 probe token 8110161920, ASSETS118 start token 8110493696, ASSETS118 end token 8109654016, TMPIMAGE119 probe token 8118411264, ASSETS117 start token 8114003968, ASSETS117 end token 8113778688, ASSETS120 start token 8099696640, ASSETS120 end token 8097738752, ASSETS121 start token 8090972160, ASSETS121 end token 8092643328, ASSETS122 start token 8083636224, ASSETS122 end token 8082812928 carried here in arithmetic.
Arithmetic: 8061521920-8076046336=-14524416
Arithmetic: 8061521920-8074383360=-12861440
Arithmetic: 8061521920-8082350080=-20828160
Arithmetic: 8061521920-8081694720=-20172800
Arithmetic: 8061521920-8093765632=-32243712
Arithmetic: 8061521920-8096612352=-35090432
Arithmetic: 8061521920-8106909696=-45387776
Arithmetic: 8061521920-8102637568=-41115648
Arithmetic: 8061521920-8110161920=-48640000
Arithmetic: 8061521920-8110493696=-48971776
Arithmetic: 8061521920-8109654016=-48132096
Arithmetic: 8061521920-8118411264=-56889344
Arithmetic: 8061521920-8114003968=-52482048
Arithmetic: 8061521920-8113778688=-52256768
Arithmetic: 8061521920-8099696640=-38174720
Arithmetic: 8061521920-8097738752=-36216832
Arithmetic: 8061521920-8090972160=-29450240
Arithmetic: 8061521920-8092643328=-31121408
Arithmetic: 8061521920-8083636224=-22114304
Arithmetic: 8061521920-8082812928=-21291008
Live free below TMPIMAGE128 probe by 14524416 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8061521920 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 8
- ZERO_PHASE_DIRS_LIVE 21
- NONZERO_TOTAL_BYTES_DEPTH2 7682059
- NONZERO_TOTAL_BYTES_DU 1366829083
- ALL_PHASE_DU_TOTAL 1367151914
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8061521920

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-128 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (21; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts (this probe: phase-flash-pit.txt, phase-mcfgint-validate.txt, phase-push42-tree.txt). Own scratch `phase-tmpimage129` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status107/release106/hangsynth99/health134/assets126/phoneready21/push199 + own — present as dir at snapshot: 4 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-release106/health134/assets126/push199 briefed ACTIVE and present; phase-status107/hangsynth99/phoneready21 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE128

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE128:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE128 census snapshot: `phase-photorec19` 0, `phase-push198` 0, `phase-release105` 0, `phase-shafix70` 93286.
New at census snapshot scan: `phase-assets126` 33016, `phase-health134` 24111, `phase-push199` 5286, `phase-release106` 4506.
Phase dirs excl. own 29 -> 29 (0; +4 new -4 gone = 0; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7708426 -> 7682059 (-26367; gone nonzero -93286,
new nonzero +66919,
net -26367).
Arithmetic: 7682059-7708426=-26367
Arithmetic: 1366829083-1366855450=-26367
Arithmetic: 1367151914-1367178281=-26367
Arithmetic: 29-29=0
Arithmetic: 8-5=3
Arithmetic: 21-24=-3
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 7615140+66919=7682059
Arithmetic: 1366762164+66919=1366829083
Arithmetic: 1366829083+322831=1367151914
Arithmetic: 33016+24111+5286+4506=66919
Arithmetic: -93286+66919=-26367
Arithmetic: 66919-93286=-26367
DU nonzero total 1366855450 -> 1366829083 (-26367). All-phase du
total 1367178281 -> 1367151914 (-26367). Zero count 24 -> 21
(depth≤2; gone zero photorec19/push198/release105, gone nonzero shafix70, new nonzero assets126/health134/push199/release106).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:13:44. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets126 | 33016 | 33016 | 2 | 2026-12-12T06:13:27+02:00 | 2026-12-12T06:13:41+02:00 | ACTIVE (briefed) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.719h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.215h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health134 | 24111 | 24111 | 1 | 2026-12-12T06:13:40+02:00 | 2026-12-12T06:13:40+02:00 | ACTIVE (briefed) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.516h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.219h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push199 | 5286 | 5286 | 1 | 2026-12-12T06:13:16+02:00 | 2026-12-12T06:13:16+02:00 | ACTIVE (briefed) |
| tmp/phase-release106 | 4506 | 4506 | 1 | 2026-12-12T06:12:15+02:00 | 2026-12-12T06:12:15+02:00 | ACTIVE (briefed) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status107, tmp/phase-hangsynth99, tmp/phase-phoneready21 no dir at snapshot scan.
Endprobe churn: no dir new/gone 29 -> 29 excl. own (listdir only); sibling snapshots unchanged.
ASSETS126 sibling audit PRESENT 36114 at probe (logs 4 at probe / 4 at endprobe, scratch PRESENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 21 depth≤2; briefed-ACTIVE dirs present
4 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7682059 B; nonzero `du -sb` total
1366829083 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367151914 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.138h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.516h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.281h old); touch newest 2026-12-11T19:50:13+02:00 (10.392h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:13:44+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE128/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 06:13:44 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE128 tokens
(untouched vs TMPIMAGE128); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.215 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.719 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.219 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:13:44+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.215h), before
2026-12-12T21:56:52+02:00 (drivers2, 15.719h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.219h). Live depth≤2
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
status107/release106/hangsynth99/health134/assets126/phoneready21/push199/tmpimage129 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE128 hours 14.257/15.762/14.261 at
its probe, TMPIMAGE127 hours 14.285/15.789/14.289 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage129.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 21 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7682059,
NONZERO_TOTAL_BYTES_DU 1366829083, ALL_PHASE_DU_TOTAL 1367151914,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.215/15.719/14.219,
prior 14.257/15.762/14.261,
prior 14.285/15.789/14.289,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status107
tmp/phase-release106 tmp/phase-hangsynth99
tmp/phase-health134 tmp/phase-assets126
tmp/phase-phoneready21 tmp/phase-push199
tmp/phase-tmpimage129 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-photorec19
tmp/phase-push198 tmp/phase-release105
tmp/phase-shafix70 tmp/stockxbl/xbl.elf,
delta arithmetic 7682059-7708426=-26367,
1366829083-1366855450=-26367, 1367151914-1367178281=-26367,
29-29=0, 8-5=3, 21-24=-3,
8061521920, 8076046336, 8074383360, 8082350080, 8081694720, 8093765632, 8096612352, 8106909696, 8102637568, 8110161920, 8110493696, 8109654016, 8118411264, 8114003968, 8113778688, 8099696640, 8097738752, 8090972160, 8092643328, 8083636224, 8082812928,
33016, 24111, 5286, 4506, 93286, 66919, -26367, -14524416, -12861440, -20828160, -20172800, -32243712, -35090432, -45387776, -41115648, -48640000, -48971776, -48132096, -56889344, -52482048, -52256768, -38174720, -36216832, -29450240, -31121408, -22114304, -21291008, 10.516, 10.392, 8.281, 11.138,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage129-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage129/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage129-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage129-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage129-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage129-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage129.py`,
`logs/phase-tmpimage129-*.log`.
