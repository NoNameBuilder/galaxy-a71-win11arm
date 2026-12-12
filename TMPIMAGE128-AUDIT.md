# TMPIMAGE128 audit — `tmp/phase-*` census #128 (REPORT ONLY)

Lane TMPIMAGE128. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage128/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage128-*.log`.
Harness: `scripts/test-tmpimage128.py`.

Sources read: `TMPIMAGE127-AUDIT.md` (31 dirs excl. own, 7 nonzero
7655578 B depth≤2 / 1366802602 B du at its snapshot, 24 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.285h /
drivers2 15.789h / pack10 14.289h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS124-AUDIT.md` sibling
snapshot-or-absent (PRESENT 39033 B at census probe this lane,
logs 8 at probe, scratch ABSENT at probe; see below).
Primary evidence: `logs/phase-tmpimage128-census.log` (probe
2026-12-12T06:11:10+02:00, cutoff 2026-12-11T06:11:10+02:00;
end listdir re-check in same log 2026-12-12T06:11:11+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status106 audit PRESENT 52540 logs 5 scratch ABSENT;
release105 audit ABSENT logs 1 scratch PRESENT;
hangsynth98 audit ABSENT logs 4 scratch ABSENT;
shafix70 audit ABSENT logs 11 scratch PRESENT;
assets124 audit PRESENT 39033 logs 8 scratch ABSENT;
photorec19 audit PRESENT 11859 logs 1 scratch PRESENT;
push197 audit PRESENT 4107 logs 4 scratch ABSENT;
tmpimage128 audit ABSENT logs 1 scratch PRESENT (own).
ACTIVE_NAMES phase-status106 phase-release105 phase-hangsynth98 phase-shafix70 phase-assets124 phase-photorec19 phase-push197 phase-tmpimage128.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed excl. own (status106 no dir at snapshot;
release105 present 0 B;
hangsynth98 no dir at snapshot;
shafix70 present 93286 B;
assets124 no dir at snapshot;
photorec19 present 0 B;
push197 no dir at snapshot).
Own `phase-tmpimage128` excluded from counts.
Churn TMPIMAGE127 probe (06:09:32) -> this probe scan (06:11:10):
`phase-photorec19` 0 B, `phase-push198` 0 B, `phase-release105` 0 B dirs new vs TMPIMAGE127 census;
`phase-assets123` 31075 B, `phase-devsess21` 2890 B, `phase-hangsynth98` 0 B, `phase-push197` 0 B, `phase-status106` 6473 B gone vs TMPIMAGE127 census;
`phase-shafix70` 0 -> 93286 B changed;
guard trio + ipa + muperfect unchanged;
ASSETS124 audit PRESENT 39033 at probe (logs 8 at probe, scratch ABSENT at scan; sibling snapshot-or-absent, may churn after).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:11:10 -> 06:11:11: no dir new/gone (29 -> 29 excl. own, listdir only);
sibling hangsynth98 logs 4 -> 7 at endprobe, others unchanged (census log ENDSIBLING lines).

Disk watch: census-live DF_FREE_LIVE 8076046336 at probe
(census log). TMPIMAGE127 probe token 8074383360, TMPIMAGE126 probe token 8082350080, TMPIMAGE125 probe token 8081694720, TMPIMAGE124 probe token 8093765632, TMPIMAGE123 probe token 8096612352, TMPIMAGE122 probe token 8106909696, TMPIMAGE121 probe token 8102637568, TMPIMAGE120 probe token 8110161920, ASSETS118 start token 8110493696, ASSETS118 end token 8109654016, TMPIMAGE119 probe token 8118411264, ASSETS117 start token 8114003968, ASSETS117 end token 8113778688, ASSETS120 start token 8099696640, ASSETS120 end token 8097738752, ASSETS121 start token 8090972160, ASSETS121 end token 8092643328, ASSETS122 start token 8083636224, ASSETS122 end token 8082812928 carried here in arithmetic.
Arithmetic: 8076046336-8074383360=1662976
Arithmetic: 8076046336-8082350080=-6303744
Arithmetic: 8076046336-8081694720=-5648384
Arithmetic: 8076046336-8093765632=-17719296
Arithmetic: 8076046336-8096612352=-20566016
Arithmetic: 8076046336-8106909696=-30863360
Arithmetic: 8076046336-8102637568=-26591232
Arithmetic: 8076046336-8110161920=-34115584
Arithmetic: 8076046336-8110493696=-34447360
Arithmetic: 8076046336-8109654016=-33607680
Arithmetic: 8076046336-8118411264=-42364928
Arithmetic: 8076046336-8114003968=-37957632
Arithmetic: 8076046336-8113778688=-37732352
Arithmetic: 8076046336-8099696640=-23650304
Arithmetic: 8076046336-8097738752=-21692416
8076046336-8090972160=-14925824
8076046336-8092643328=-16596992
8076046336-8083636224=-7589888
8076046336-8082812928=-6766592
Live free above TMPIMAGE127 probe by 1662976 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8076046336 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7708426
- NONZERO_TOTAL_BYTES_DU 1366855450
- ALL_PHASE_DU_TOTAL 1367178281
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8076046336

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-127 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts (this probe: phase-flash-pit.txt, phase-mcfgint-validate.txt, phase-push42-tree.txt). Own scratch `phase-tmpimage128` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status106/release105/hangsynth98/shafix70/assets124/photorec19/push197 + own — present as dir at snapshot: 3 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-push198, not briefed ACTIVE this lane; phase-release105/shafix70/photorec19 briefed ACTIVE and present; phase-status106/hangsynth98/assets124/push197 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE127

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE127:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE127 census snapshot: `phase-assets123` 31075, `phase-devsess21` 2890, `phase-hangsynth98` 0, `phase-push197` 0, `phase-status106` 6473.
New at census snapshot scan: `phase-photorec19` 0, `phase-push198` 0, `phase-release105` 0.
Changed: `phase-shafix70` 0 -> 93286 (+93286).
Phase dirs excl. own 31 -> 29 (-2; +3 new -5 gone = -2; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7655578 -> 7708426 (+52848; gone nonzero -40438,
changed shafix70 +93286,
net +52848).
Arithmetic: 7708426-7655578=52848
Arithmetic: 1366855450-1366802602=52848
Arithmetic: 1367178281-1367125433=52848
Arithmetic: 29-31=-2
Arithmetic: 5-7=-2
Arithmetic: 24-24=0
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 7615140+93286=7708426
Arithmetic: 1366762164+93286=1366855450
Arithmetic: 31075+2890+6473=40438
Arithmetic: 0+93286=93286
Arithmetic: -40438+93286=52848
Arithmetic: 93286-40438=52848
DU nonzero total 1366802602 -> 1366855450 (+52848). All-phase du
total 1367125433 -> 1367178281 (+52848). Zero count 24 -> 24
(depth≤2; new zero photorec19/push198/release105, gone zero hangsynth98/push197, shafix70 zero->nonzero).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:11:10. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.762h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.257h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.473h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.261h remaining) |
| tmp/phase-photorec19 | 0 | 0 | 0 | 2026-12-12T06:10:49+02:00 | 2026-12-12T06:10:49+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push198 | 0 | 0 | 0 | 2026-12-12T06:11:08+02:00 | 2026-12-12T06:11:08+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-release105 | 0 | 0 | 0 | 2026-12-12T06:10:54+02:00 | 2026-12-12T06:10:54+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-shafix70 | 93286 | 93286 | 2 | 2026-12-12T06:10:58+02:00 | 2026-12-12T06:10:58+02:00 | ACTIVE (briefed) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status106, tmp/phase-hangsynth98, tmp/phase-assets124, tmp/phase-push197 no dir at snapshot scan.
Endprobe churn: no dir new/gone 29 -> 29 excl. own (listdir only); sibling hangsynth98 logs 4 -> 7 only.
ASSETS124 sibling audit PRESENT 39033 at probe (logs 8 at probe / 8 at endprobe, scratch ABSENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
3 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7708426 B; nonzero `du -sb` total
1366855450 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367178281 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.096h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.473h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.238h old); touch newest 2026-12-11T19:50:13+02:00 (10.349h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:11:10+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE127/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 06:11:10 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE127 tokens
(untouched vs TMPIMAGE127); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.257 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.762 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.261 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:11:10+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.257h), before
2026-12-12T21:56:52+02:00 (drivers2, 15.762h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.261h). Live depth≤2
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
status106/release105/hangsynth98/shafix70/assets124/photorec19/push197/tmpimage128 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE127 hours 14.285/15.789/14.289 at
its probe, TMPIMAGE126 hours 14.310/15.814/14.314 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage128.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7708426,
NONZERO_TOTAL_BYTES_DU 1366855450, ALL_PHASE_DU_TOTAL 1367178281,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.257/15.762/14.261,
prior 14.285/15.789/14.289,
prior 14.310/15.814/14.314,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status106
tmp/phase-release105 tmp/phase-hangsynth98
tmp/phase-shafix70 tmp/phase-assets124
tmp/phase-photorec19 tmp/phase-push197
tmp/phase-tmpimage128 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-push198 tmp/stockxbl/xbl.elf,
delta arithmetic 7708426-7655578=52848,
1366855450-1366802602=52848, 1367178281-1367125433=52848,
29-31=-2, 5-7=-2, 24-24=0,
8076046336, 8074383360, 8082350080, 8081694720, 8093765632, 8096612352, 8106909696, 8102637568, 8110161920, 8110493696, 8109654016, 8118411264, 8114003968, 8113778688, 8099696640, 8097738752, 8090972160, 8092643328, 8083636224, 8082812928,
93286, 31075, 2890, 6473, 40438, 52848, 1662976, -6303744, -5648384, -17719296, -20566016, -30863360, -26591232, -34115584, -34447360, -33607680, -42364928, -37957632, -37732352, -23650304, -21692416, -14925824, -16596992, -7589888, -6766592, 10.473, 10.349, 8.238, 11.096,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage128-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage128/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage128-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage128-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage128-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage128-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage128.py`,
`logs/phase-tmpimage128-*.log`.
