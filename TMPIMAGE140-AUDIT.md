# TMPIMAGE140 audit — `tmp/phase-*` census #140 (REPORT ONLY)

Lane TMPIMAGE140. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage140/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage140-*.log`.
Harness: `scripts/test-tmpimage140.py`.

Sources read: `TMPIMAGE139-AUDIT.md` (29 dirs excl. own, 7 nonzero
7730545 B depth≤2 / 1366877569 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 13.908h /
drivers2 15.412h / pack10 13.912h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS137-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe this lane,
logs 3 at probe / 3 at endprobe, scratch PRESENT at probe; see below).
Primary evidence: `logs/phase-tmpimage140-census.log` (probe
2026-12-12T06:33:38+02:00, cutoff 2026-12-11T06:33:38+02:00;
end listdir re-check in same log 2026-12-12T06:33:39+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status115 audit PRESENT 45045 logs 1 scratch PRESENT;
release115 audit PRESENT 28320 logs 4 scratch ABSENT;
hangsynth107 audit ABSENT logs 0 scratch ABSENT;
health142 audit PRESENT 16881 logs 20 scratch ABSENT;
assets137 audit ABSENT logs 3 scratch PRESENT;
phoneready23 audit PRESENT 9931 logs 4 scratch ABSENT;
push206 audit PRESENT 4281 logs 3 scratch ABSENT;
push207 audit ABSENT logs 0 scratch ABSENT;
tmpimage140 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status115 phase-release115 phase-hangsynth107 phase-health142 phase-assets137 phase-phoneready23 phase-push206 phase-push207 phase-tmpimage140.
Push lane derived live at probe: push206 (audit PRESENT, logs 3);
push207 ABSENT audit/logs/scratch at probe and endprobe.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
2 of 7 briefed excl. own (status115 present 0 B, release115 no dir at snapshot, hangsynth107 no dir at snapshot, health142 no dir at snapshot, assets137 present 3251 B, phoneready23 no dir at snapshot, push206 no dir at snapshot).
Own `phase-tmpimage140` excluded from counts.
Churn TMPIMAGE139 probe (06:32:07) -> this probe scan (06:33:38):
`phase-assets137`, `phase-health143`, `phase-status115` dirs new vs TMPIMAGE139 census;
`phase-assets136`, `phase-hangsynth106`, `phase-health142`, `phase-push206` gone vs TMPIMAGE139 census;
guard trio + ipa + muperfect unchanged;
ASSETS137 audit ABSENT at probe (logs 3 at probe / 3 at endprobe, scratch PRESENT at scan; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:33:38 -> 06:33:39: no dir new/gone (28 -> 28 excl. own, listdir only);
sibling snapshots unchanged at probe vs endprobe (census log SIBLING ENDPROBE lines).

Disk watch: census-live DF_FREE_LIVE 7992934400 at probe
(census log). TMPIMAGE139 probe token 8008417280, TMPIMAGE138 probe token 8010579968, TMPIMAGE137 probe token 8018886656, TMPIMAGE136 probe token 8017780736, TMPIMAGE135 probe token 8023052288, TMPIMAGE134 probe token 8030666752, TMPIMAGE133 probe token 8034557952, TMPIMAGE132 probe token 8042741760, TMPIMAGE131 probe token 8050077696, TMPIMAGE130 probe token 8066498560 carried here in arithmetic.
Arithmetic: 7992934400-8008417280=-15482880
Arithmetic: 7992934400-8010579968=-17645568
Arithmetic: 7992934400-8018886656=-25952256
Arithmetic: 7992934400-8017780736=-24846336
Arithmetic: 7992934400-8023052288=-30117888
Arithmetic: 7992934400-8030666752=-37732352
Arithmetic: 7992934400-8034557952=-41623552
Arithmetic: 7992934400-8042741760=-49807360
Arithmetic: 7992934400-8050077696=-57143296
Arithmetic: 7992934400-8066498560=-73564160
Live free vs TMPIMAGE139 probe by -15482880 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7992934400 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7618391
- NONZERO_TOTAL_BYTES_DU 1366765415
- ALL_PHASE_DU_TOTAL 1367088246
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7992934400

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-139 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2, and briefed `phase-status115` 0 B).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts (this probe: phase-flash-pit.txt, phase-mcfgint-validate.txt, phase-push42-tree.txt). Own scratch `phase-tmpimage140` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status115/release115/hangsynth107/health142/assets137/phoneready23/push206-or-207 derived push206 + own — present as dir at snapshot: 2 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa and phase-health143, not briefed ACTIVE this lane; phase-status115/assets137 briefed ACTIVE and present; phase-release115/hangsynth107/health142/phoneready23/push206 briefed ACTIVE but no dir at snapshot; phase-push207 absent everywhere at probe).

## Delta vs TMPIMAGE139

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE139:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE139 census snapshot: `phase-assets136`, `phase-hangsynth106`, `phase-health142`, `phase-push206`.
New at census snapshot scan: `phase-assets137`, `phase-health143`, `phase-status115`.
Phase dirs excl. own 29 -> 28 (-1; +3 new -4 gone = -1; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7730545 -> 7618391 (-112154; gone nonzero +115405,
new nonzero +3251 (phase-assets137 3251),
net -112154).
Arithmetic: 7618391-7730545=-112154
Arithmetic: 1366765415-1366877569=-112154
Arithmetic: 1367088246-1367200400=-112154
Arithmetic: 28-29=-1
Arithmetic: 5-7=-2
Arithmetic: 23-22=1
Arithmetic: 2747+53896+58762=115405
Arithmetic: 3251-115405=-112154
Arithmetic: 7730545-115405=7615140
Arithmetic: 7615140+3251=7618391
Arithmetic: 1366877569-115405=1366762164
Arithmetic: 1366762164+3251=1366765415
Arithmetic: 1367200400-115405=1367084995
Arithmetic: 1367084995+3251=1367088246
Arithmetic: 3251+11997+1668659+117808+5816676=7618391
Arithmetic: 3251+430722241+929689528+117808+6232587=1366765415
Arithmetic: 1366765415+322831=1367088246
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 7497332+117808=7615140
Arithmetic: 7615140+3251=7618391
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+3251=1366765415
DU nonzero total 1366877569 -> 1366765415 (-112154). All-phase du
total 1367200400 -> 1367088246 (-112154). Zero count 22 -> 23
(depth≤2; gone zero health142 + nonzero assets136/hangsynth106/push206, new zero health143/status115 + nonzero assets137).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS137 audit ABSENT at probe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:33:38. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets137 | 3251 | 3251 | 1 | 2026-12-12T06:33:07+02:00 | 2026-12-12T06:33:07+02:00 | ACTIVE (briefed, 0.009h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.387h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.883h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health143 | 0 | 0 | 0 | 2026-12-12T06:33:17+02:00 | 2026-12-12T06:33:17+02:00 | ZERO (ACTIVE-UNKNOWN <24h, not briefed) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.848h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.887h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status115 | 0 | 0 | 0 | 2026-12-12T06:32:33+02:00 | 2026-12-12T06:32:33+02:00 | ACTIVE (briefed, ZERO depth≤2) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release115, tmp/phase-hangsynth107, tmp/phase-health142, tmp/phase-phoneready23, tmp/phase-push206 no dir at snapshot scan; tmp/phase-push207 absent everywhere at probe.
Endprobe churn: no dir new/gone 28 -> 28 excl. own (listdir only); sibling snapshots identical probe vs endprobe.
ASSETS137 sibling audit ABSENT at probe (logs 3 at probe / 3 at endprobe, scratch PRESENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
2 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7618391 B; nonzero `du -sb` total
1366765415 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367088246 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.470h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.848h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.613h old); touch newest 2026-12-11T19:50:13+02:00 (10.724h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:33:38+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE139/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T06:33:38+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE139 tokens
(untouched vs TMPIMAGE139); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.883 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.387 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.887 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:33:38+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.883h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 15.387h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.887h remaining). Live depth≤2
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
status115/release115/hangsynth107/health142/assets137/phoneready23/push206/push207/tmpimage140 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE139 hours 13.908/15.412/13.912 at
its probe, TMPIMAGE138 hours 13.941/15.445/13.945, TMPIMAGE137 hours 13.976/15.481/13.980 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage140.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7618391,
NONZERO_TOTAL_BYTES_DU 1366765415, ALL_PHASE_DU_TOTAL 1367088246,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.883/15.387/13.887,
prior 13.908/15.412/13.912,
prior 13.941/15.445/13.945,
prior 13.976/15.481/13.980,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status115
tmp/phase-release115 tmp/phase-hangsynth107
tmp/phase-health142 tmp/phase-assets137
tmp/phase-phoneready23 tmp/phase-push206
tmp/phase-push207 tmp/phase-tmpimage140 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets136
tmp/phase-hangsynth106 tmp/phase-health143,
tmp/stockxbl/xbl.elf,
delta arithmetic 7618391-7730545=-112154,
1366765415-1366877569=-112154, 1367088246-1367200400=-112154,
28-29=-1, 5-7=-2, 23-22=1,
7992934400, 8008417280, 8010579968, 8018886656, 8017780736, 8023052288, 8030666752, 8034557952, 8042741760, 8050077696, 8066498560,
115405, 3251, -112154, -15482880, -17645568, -25952256, -24846336, -30117888, -37732352, -41623552, -49807360, -57143296, -73564160, 10.848, 10.724, 8.613, 11.470,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage140-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage140/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage140-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage140-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage140-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage140-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage140.py`,
`logs/phase-tmpimage140-*.log`.
