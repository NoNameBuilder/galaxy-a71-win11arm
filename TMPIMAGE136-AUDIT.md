# TMPIMAGE136 audit — `tmp/phase-*` census #136 (REPORT ONLY)

Lane TMPIMAGE136. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage136/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage136-*.log`.
Harness: `scripts/test-tmpimage136.py`.

Sources read: `TMPIMAGE135-AUDIT.md` (28 dirs excl. own, 5 nonzero
7617905 B depth≤2 / 1366764929 B du at its snapshot, 23 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.037h /
drivers2 15.541h / pack10 14.041h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS132-AUDIT.md` sibling
snapshot-or-absent (PRESENT 41093 B at census probe this lane,
logs 8 at probe / 8 at endprobe, scratch ABSENT at probe; see below).
Primary evidence: `logs/phase-tmpimage136-census.log` (probe
2026-12-12T06:26:06+02:00, cutoff 2026-12-11T06:26:06+02:00;
end listdir re-check in same log 2026-12-12T06:26:07+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status112 audit ABSENT logs 1 scratch PRESENT;
release112 audit PRESENT 27741 logs 5 scratch ABSENT;
hangsynth104 audit ABSENT logs 3 scratch ABSENT;
health139 audit PRESENT 23660 logs 18 scratch ABSENT;
assets132 audit PRESENT 41093 logs 8 scratch ABSENT;
stocksess23 audit PRESENT 14605 logs 1 scratch PRESENT;
push204 audit ABSENT logs 1 scratch PRESENT;
tmpimage136 audit ABSENT logs 1 scratch PRESENT (own).
ACTIVE_NAMES phase-status112 phase-release112 phase-hangsynth104 phase-health139 phase-assets132 phase-stocksess23 phase-push204 phase-tmpimage136.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed excl. own (status112 present 0 B;
release112 no dir at snapshot;
hangsynth104 no dir at snapshot;
health139 no dir at snapshot;
assets132 no dir at snapshot;
stocksess23 present 0 B;
push204 present 0 B).
Own `phase-tmpimage136` excluded from counts.
Churn TMPIMAGE135 probe (06:24:23) -> this probe scan (06:26:06):
`phase-assets133` 0 B, `phase-health140` 0 B, `phase-push204` 0 B, `phase-status112` 0 B, `phase-stocksess23` 0 B dirs new vs TMPIMAGE135 census;
`phase-assets132` 2765 B, `phase-health139` 0 B, `phase-status111` 0 B gone vs TMPIMAGE135 census;
guard trio + ipa + muperfect unchanged;
ASSETS132 audit PRESENT 41093 B at probe (logs 8 at probe / 8 at endprobe, scratch ABSENT at scan; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:26:06 -> 06:26:07: no dir new/gone (30 -> 30 excl. own, listdir only);
sibling logs stocksess23 1 -> 2, push204 1 -> 2 at endprobe, other sibling snapshots unchanged (census log ENDSIBLING lines).

Disk watch: census-live DF_FREE_LIVE 8017780736 at probe
(census log). TMPIMAGE135 probe token 8023052288, TMPIMAGE134 probe token 8030666752, TMPIMAGE133 probe token 8034557952, TMPIMAGE132 probe token 8042741760, TMPIMAGE131 probe token 8050077696, TMPIMAGE130 probe token 8066498560 carried here in arithmetic.
Arithmetic: 8017780736-8023052288=-5271552
Arithmetic: 8017780736-8030666752=-12886016
Arithmetic: 8017780736-8034557952=-16777216
Arithmetic: 8017780736-8042741760=-24961024
Arithmetic: 8017780736-8050077696=-32296960
Arithmetic: 8017780736-8066498560=-48717824
Live free below TMPIMAGE135 probe by 5271552 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8017780736 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 26
- NONZERO_TOTAL_BYTES_DEPTH2 7615140
- NONZERO_TOTAL_BYTES_DU 1366762164
- ALL_PHASE_DU_TOTAL 1367084995
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8017780736

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-135 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (26; incl. `phase-muperfect` du 322831 below
depth2, and briefed `phase-status112`/`phase-stocksess23`/`phase-push204` 0 B).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts (this probe: phase-flash-pit.txt, phase-mcfgint-validate.txt, phase-push42-tree.txt). Own scratch `phase-tmpimage136` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status112/release112/hangsynth104/health139/assets132/stocksess23/push204 + own — present as dir at snapshot: 3 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-assets133, phase-health140, not briefed ACTIVE this lane; phase-status112/stocksess23/push204 briefed ACTIVE and present; phase-release112/hangsynth104/health139/assets132 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE135

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE135:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE135 census snapshot: `phase-assets132` 2765, `phase-health139` 0, `phase-status111` 0.
New at census snapshot scan: `phase-assets133` 0, `phase-health140` 0, `phase-push204` 0, `phase-status112` 0, `phase-stocksess23` 0.
Phase dirs excl. own 28 -> 30 (+2; +5 new -3 gone = +2; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7617905 -> 7615140 (-2765; gone nonzero -2765,
new nonzero +0,
net -2765).
Arithmetic: 7615140-7617905=-2765
Arithmetic: 1366762164-1366764929=-2765
Arithmetic: 1367084995-1367087760=-2765
Arithmetic: 30-28=2
Arithmetic: 4-5=-1
Arithmetic: 26-23=3
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 7617905-2765=7615140
Arithmetic: 1366764929-2765=1366762164
Arithmetic: 1367087760-2765=1367084995
Arithmetic: 0-2765=-2765
DU nonzero total 1366764929 -> 1366762164 (-2765). All-phase du
total 1367087760 -> 1367084995 (-2765). Zero count 23 -> 26
(depth≤2; gone nonzero assets132 + zero health139/status111, new nonzero none + zero assets133/health140/push204/status112/stocksess23).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS132 audit PRESENT 41093 B at probe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:26:06. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets133 | 0 | 0 | 0 | 2026-12-12T06:26:03+02:00 | 2026-12-12T06:26:03+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.513h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.009h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health140 | 0 | 0 | 0 | 2026-12-12T06:26:06+02:00 | 2026-12-12T06:26:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.722h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.012h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push204 | 0 | 0 | 0 | 2026-12-12T06:25:34+02:00 | 2026-12-12T06:25:34+02:00 | ACTIVE (briefed, ZERO depth≤2) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status112 | 0 | 0 | 0 | 2026-12-12T06:24:57+02:00 | 2026-12-12T06:24:57+02:00 | ACTIVE (briefed, ZERO depth≤2) |
| tmp/phase-stocksess23 | 0 | 0 | 0 | 2026-12-12T06:24:50+02:00 | 2026-12-12T06:24:50+02:00 | ACTIVE (briefed, ZERO depth≤2) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release112, tmp/phase-hangsynth104, tmp/phase-health139, tmp/phase-assets132 no dir at snapshot scan.
Endprobe churn: no dir new/gone 30 -> 30 excl. own (listdir only); sibling logs stocksess23/push204 +1 each.
ASSETS132 sibling audit PRESENT 41093 B at probe (logs 8 at probe / 8 at endprobe, scratch ABSENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 26 depth≤2; briefed-ACTIVE dirs present
3 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7615140 B; nonzero `du -sb` total
1366762164 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367084995 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.344h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.722h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.487h old); touch newest 2026-12-11T19:50:13+02:00 (10.598h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:26:06+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE135/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 06:26:06 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE135 tokens
(untouched vs TMPIMAGE135); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.009 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.513 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.012 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:26:06+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.009h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 15.513h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 14.012h remaining). Live depth≤2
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
status112/release112/hangsynth104/health139/assets132/stocksess23/push204/tmpimage136 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE135 hours 14.037/15.541/14.041 at
its probe, TMPIMAGE134 hours 14.061/15.566/14.065, TMPIMAGE133 hours 14.087/15.591/14.091 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage136.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 26 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7615140,
NONZERO_TOTAL_BYTES_DU 1366762164, ALL_PHASE_DU_TOTAL 1367084995,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.009/15.513/14.012,
prior 14.037/15.541/14.041,
prior 14.061/15.566/14.065,
prior 14.087/15.591/14.091,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status112
tmp/phase-release112 tmp/phase-hangsynth104
tmp/phase-health139 tmp/phase-assets132
tmp/phase-stocksess23 tmp/phase-push204
tmp/phase-tmpimage136 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets133
tmp/phase-health140 tmp/phase-status111,
tmp/stockxbl/xbl.elf,
delta arithmetic 7615140-7617905=-2765,
1366762164-1366764929=-2765, 1367084995-1367087760=-2765,
30-28=2, 4-5=-1, 26-23=3,
8017780736, 8023052288, 8030666752, 8034557952, 8042741760, 8050077696, 8066498560,
2765, -2765, -5271552, -12886016, -16777216, -24961024, -32296960, -48717824, 10.722, 10.598, 8.487, 11.344,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage136-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage136/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage136-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage136-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage136-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage136-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage136.py`,
`logs/phase-tmpimage136-*.log`.
