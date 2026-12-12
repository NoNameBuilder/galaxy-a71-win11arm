# TMPIMAGE125 audit — `tmp/phase-*` census #125 (REPORT ONLY)

Lane TMPIMAGE125. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage125/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage125-*.log`.
Harness: `scripts/test-tmpimage125.py`.

Sources read: `TMPIMAGE124-AUDIT.md` (28 dirs excl. own, 4 nonzero
7615140 B depth≤2 / 1366762164 B du at its snapshot, 24 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.375h /
drivers2 15.879h / pack10 14.379h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS121-AUDIT.md` sibling
snapshot-or-absent (PRESENT 35177 B at census probe this lane,
logs 8 at probe, scratch ABSENT at probe scan; see below).
Primary evidence: `logs/phase-tmpimage125-census.log` (probe
2026-12-12T06:06:44+02:00, cutoff 2026-12-11T06:06:44+02:00;
end listdir re-check in same log 2026-12-12T06:06:45+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status105 audit PRESENT 49557 logs 1 scratch PRESENT;
release103 audit ABSENT logs 1 scratch PRESENT;
hangsynth96 audit ABSENT logs 6 scratch ABSENT;
health132 audit PRESENT 23841 logs 16 scratch PRESENT;
assets121 audit PRESENT 35177 logs 8 scratch ABSENT;
stockready19 audit PRESENT 9759 logs 5 scratch ABSENT;
push196 audit ABSENT logs 1 scratch PRESENT;
tmpimage125 audit ABSENT logs 1 scratch PRESENT (own).
ACTIVE_NAMES phase-status105 phase-release103 phase-hangsynth96 phase-health132 phase-assets121 phase-stockready19 phase-push196 phase-tmpimage125.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed excl. own (status105 present 0 B;
release103 present 0 B;
hangsynth96 no dir at snapshot;
health132 present 61730 B;
assets121 no dir at snapshot;
stockready19 no dir at snapshot;
push196 present 4156 B).
Own `phase-tmpimage125` excluded from counts.
Churn TMPIMAGE124 probe (06:04:07) -> this probe scan (06:06:44):
`phase-assets122` 2609 B, `phase-health132` 61730 B, `phase-push196` 4156 B, `phase-release103` 0 B, `phase-status105` 0 B dirs new vs TMPIMAGE124 census;
`phase-push195` 0 B, `phase-status104` 0 B, `phase-stockready19` 0 B gone vs TMPIMAGE124 census;
guard trio + ipa + muperfect unchanged;
ASSETS121 audit PRESENT 35177 at probe (logs 8 at probe, scratch ABSENT at scan; sibling snapshot-or-absent, may churn after).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:06:44 -> 06:06:45: no dir new/gone (30 -> 30 excl. own, listdir only);
sibling snapshots unchanged at endprobe (census log ENDSIBLING lines).

Disk watch: census-live DF_FREE_LIVE 8081694720 at probe
(census log). TMPIMAGE124 probe token 8093765632, TMPIMAGE123 probe token 8096612352, TMPIMAGE122 probe token 8106909696, TMPIMAGE121 probe token 8102637568, TMPIMAGE120 probe token 8110161920, ASSETS118 start token 8110493696, ASSETS118 end token 8109654016, TMPIMAGE119 probe token 8118411264, ASSETS117 start token 8114003968, ASSETS117 end token 8113778688, ASSETS120 start token 8099696640, ASSETS120 end token 8097738752, ASSETS121 start token 8090972160, ASSETS121 end token 8092643328 carried here in arithmetic.
Arithmetic: 8081694720-8093765632=-12070912
Arithmetic: 8081694720-8096612352=-14917632
Arithmetic: 8081694720-8106909696=-25214976
Arithmetic: 8081694720-8102637568=-20942848
Arithmetic: 8081694720-8110161920=-28467200
Arithmetic: 8081694720-8110493696=-28798976
Arithmetic: 8081694720-8109654016=-27959296
Arithmetic: 8081694720-8118411264=-36716544
Arithmetic: 8081694720-8114003968=-32309248
Arithmetic: 8081694720-8113778688=-32083968
Arithmetic: 8081694720-8099696640=-18001920
Arithmetic: 8081694720-8097738752=-16044032
8081694720-8090972160=-9277440
8081694720-8092643328=-10948608
Live free below TMPIMAGE124 probe by 12070912 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8081694720 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7683635
- NONZERO_TOTAL_BYTES_DU 1366830659
- ALL_PHASE_DU_TOTAL 1367153490
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8081694720

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-124 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts (this probe: phase-flash-pit.txt, phase-mcfgint-validate.txt, phase-push42-tree.txt). Own scratch `phase-tmpimage125` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status105/release103/hangsynth96/health132/assets121/stockready19/push196 + own — present as dir at snapshot: 4 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-assets122, not briefed ACTIVE this lane; phase-status105/release103/health132/push196 briefed ACTIVE and present; phase-hangsynth96/assets121/stockready19 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE124

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE124:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE124 census snapshot: `phase-push195` 0, `phase-status104` 0, `phase-stockready19` 0.
New at census snapshot scan: `phase-assets122` 2609, `phase-health132` 61730, `phase-push196` 4156, `phase-release103` 0, `phase-status105` 0.
Changed: none among retained dirs (guard trio + ipa + muperfect unchanged; retained zero dirs mtimes unchanged except new dirs).
Phase dirs excl. own 28 -> 30 (+2; +5 new -3 gone = +2; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7615140 -> 7683635 (+68495; gone nonzero +0,
new nonzero +68495, changed 0,
net +68495).
Arithmetic: 7683635-7615140=68495
Arithmetic: 1366830659-1366762164=68495
Arithmetic: 1367153490-1367084995=68495
Arithmetic: 30-28=2
Arithmetic: 7-4=3
Arithmetic: 23-24=-1
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 2609+61730+4156=68495
Arithmetic: 0+0+0=0
Arithmetic: 23841-22379=1462
DU nonzero total 1366762164 -> 1366830659 (+68495). All-phase du
total 1367084995 -> 1367153490 (+68495). Zero count 24 -> 23
(depth≤2; new zero release103+status105, gone zero push195/status104/stockready19, new nonzero assets122/health132/push196).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:06:44. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets122 | 2609 | 2609 | 1 | 2026-12-12T06:06:25+02:00 | 2026-12-12T06:06:25+02:00 | ACTIVE-UNKNOWN (<24h, 0.005h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.836h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.331h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health132 | 61730 | 61730 | 23 | 2026-12-12T06:06:40+02:00 | 2026-12-12T06:06:40+02:00 | ACTIVE (briefed) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.399h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.335h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push196 | 4156 | 4156 | 2 | 2026-12-12T06:06:11+02:00 | 2026-12-12T06:06:11+02:00 | ACTIVE (briefed) |
| tmp/phase-release103 | 0 | 0 | 0 | 2026-12-12T06:06:09+02:00 | 2026-12-12T06:06:09+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status105 | 0 | 0 | 0 | 2026-12-12T06:05:14+02:00 | 2026-12-12T06:05:14+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth96, tmp/phase-assets121, tmp/phase-stockready19 no dir at snapshot scan.
Endprobe churn: no dir new/gone 30 -> 30 excl. own (listdir only); sibling snapshots unchanged.
ASSETS121 sibling audit PRESENT 35177 at probe (logs 8 at probe / 8 at endprobe, scratch ABSENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
4 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7683635 B; nonzero `du -sb` total
1366830659 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367153490 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.022h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.399h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.164h old); touch newest 2026-12-11T19:50:13+02:00 (10.275h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:06:44+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE124/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 06:06:44 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE124 tokens
(untouched vs TMPIMAGE124); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.331 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.836 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.335 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:06:44+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.331h), before
2026-12-12T21:56:52+02:00 (drivers2, 15.836h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.335h). Live depth≤2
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
status105/release103/hangsynth96/health132/assets121/stockready19/push196/tmpimage125 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE124 hours 14.375/15.879/14.379 at
its probe, TMPIMAGE123 hours 14.405/15.909/14.409 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage125.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7683635,
NONZERO_TOTAL_BYTES_DU 1366830659, ALL_PHASE_DU_TOTAL 1367153490,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.331/15.836/14.335,
prior 14.375/15.879/14.379,
prior 14.405/15.909/14.409,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status105
tmp/phase-release103 tmp/phase-hangsynth96
tmp/phase-health132 tmp/phase-assets121
tmp/phase-stockready19 tmp/phase-push196
tmp/phase-tmpimage125 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets122 tmp/stockxbl/xbl.elf,
delta arithmetic 7683635-7615140=68495,
1366830659-1366762164=68495, 1367153490-1367084995=68495,
30-28=2, 7-4=3, 23-24=-1,
8081694720, 8093765632, 8096612352, 8106909696, 8102637568, 8110161920, 8110493696, 8109654016, 8118411264, 8114003968, 8113778688, 8099696640, 8097738752, 8090972160, 8092643328,
49557, 23841, 35177, 9759, 2609, 61730, 4156, 68495, 1462, -12070912, -14917632, -25214976, -20942848, -28467200, -28798976, -27959296, -36716544, -32309248, -32083968, -18001920, -16044032, -9277440, -10948608, 10.399, 10.275, 8.164, 11.022,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage125-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage125/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage125-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage125-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage125-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage125-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage125.py`,
`logs/phase-tmpimage125-*.log`.
