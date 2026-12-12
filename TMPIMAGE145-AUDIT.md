# TMPIMAGE145 audit — `tmp/phase-*` census #145 (REPORT ONLY)

Lane TMPIMAGE145. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage145/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage145-*.log`.
Harness: `scripts/test-tmpimage145.py`.

Sources read: `TMPIMAGE144-AUDIT.md` (29 dirs excl. own, 6 nonzero
7712945 B depth≤2 / 1366859969 B du, 23 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 13.761h /
drivers2 15.266h / pack10 13.765h remaining then at
2026-12-12T06:40:56+02:00, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS142-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe this lane,
present at endprobe, see below).
Primary evidence: `logs/phase-tmpimage145-census.log` (probe
2026-12-12T06:42:18+02:00, cutoff 2026-12-11T06:42:18+02:00;
end listdir re-check in same log 2026-12-12T06:42:19+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status119 audit ABSENT logs 1 scratch PRESENT;
release120 audit PRESENT 28250 logs 0 scratch ABSENT;
hangsynth110 audit ABSENT logs 1 scratch PRESENT;
health146 audit PRESENT 18976 logs 17 scratch PRESENT;
assets142 audit ABSENT logs 3 scratch PRESENT;
photorec22 audit PRESENT 12133 logs 6 scratch ABSENT;
push210 audit ABSENT logs 0 scratch PRESENT;
tmpimage145 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-assets142 phase-hangsynth110 phase-health146 phase-push210 phase-status119 phase-tmpimage145.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
5 of 7 briefed excl. own (assets142 present 20571 B, hangsynth110 present 0 B, health146 present 18976 B, push210 present 0 B, status119 present 5264 B; release120/photorec22 no dir at snapshot).
Own `phase-tmpimage145` excluded from counts.
Churn TMPIMAGE144 probe (06:40:56) -> this probe scan (06:42:18):
`phase-assets142`, `phase-hangsynth110`, `phase-status119` dirs new at census snapshot vs TMPIMAGE144 census;
`phase-assets141`, `phase-hangsynth109` gone vs TMPIMAGE144 census;
`phase-photorec22` dir seen in pre-census ls (06:41:59) but ABSENT at probe (audit PRESENT 12133, scratch ABSENT) — volatile churn, not counted at snapshot;
`phase-health146` still present, size 0 -> 18976 B;
guard trio + ipa + muperfect unchanged;
ASSETS142 audit ABSENT at probe (logs 3 at probe / 4 at endprobe, scratch PRESENT at scan; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:42:18 -> 06:42:19: no dir new/gone (30 -> 30 excl. own, listdir only);
sibling snapshots unchanged at probe vs endprobe except assets142 audit ABSENT -> PRESENT 30884 logs 3 -> 4 (scratch PRESENT at both; census log SIBLING ENDPROBE lines).

Disk watch: census-live DF_FREE_LIVE 7967043584 at probe
(census log). TMPIMAGE144 probe token 7968624640, TMPIMAGE143 probe token 7971840000, TMPIMAGE142 probe token 7979261952, TMPIMAGE141 probe token 7990595584, TMPIMAGE140 probe token 7992934400 carried here in arithmetic.
Arithmetic: 7967043584-7968624640=-1581056
Arithmetic: 7967043584-7971840000=-4796416
Arithmetic: 7967043584-7979261952=-12218368
Arithmetic: 7967043584-7990595584=-23552000
Arithmetic: 7967043584-7992934400=-25890816
Live free vs TMPIMAGE144 probe by -1581056 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7967043584 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7659951
- NONZERO_TOTAL_BYTES_DU 1366806975
- ALL_PHASE_DU_TOTAL 1367129806
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7967043584

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-144 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage145` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status119/release120/hangsynth110/health146/assets142/photorec22/push210 + own — present as dir at snapshot: 5 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-assets142/hangsynth110/health146/push210/status119 briefed ACTIVE and present; phase-release120/phase-photorec22 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE144

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE144:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE144 census snapshot: `phase-assets141`, `phase-hangsynth109`.
New at census snapshot scan: `phase-assets142`, `phase-hangsynth110`, `phase-status119`.
Phase dirs excl. own 29 -> 30 (+1; +3 new -2 gone = +1; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7712945 -> 7659951 (-52994; gone nonzero +97805,
new nonzero +25835 (phase-assets142 20571 + phase-status119 5264, plus zero hangsynth110),
health146 delta +18976 (0 -> 18976),
net -52994).
Arithmetic: 7659951-7712945=-52994
Arithmetic: 1366806975-1366859969=-52994
Arithmetic: 1367129806-1367182800=-52994
Arithmetic: 30-29=1
Arithmetic: 7-6=1
Arithmetic: 23-23=0
Arithmetic: 20571+5264=25835
Arithmetic: 25825+71980=97805
Arithmetic: 20571+5264+18976=44811
Arithmetic: 97805-44811=52994
Arithmetic: 7712945-97805=7615140
Arithmetic: 7615140+25835=7640975
Arithmetic: 7640975+18976=7659951
Arithmetic: 25825+71980=97805
Arithmetic: 20571+11997+1668659+18976+117808+5816676+5264=7659951
Arithmetic: 20571+430722241+929689528+18976+117808+6232587+5264=1366806975
Arithmetic: 1366806975+322831=1367129806
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 7497332+117808=7615140
Arithmetic: 7615140+97805=7712945
Arithmetic: 1366644356+117808=1366762164
DU nonzero total 1366859969 -> 1366806975 (-52994). All-phase du
total 1367182800 -> 1367129806 (-52994). Zero count 23 -> 23
(depth≤2; gone nonzero assets141/hangsynth109, new zero hangsynth110, health146 zero -> nonzero).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS142 audit ABSENT at probe, PRESENT at endprobe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:42:18. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets142 | 20571 | 20571 | 2 | 2026-12-12T06:42:14+02:00 | 2026-12-12T06:42:14+02:00 | ACTIVE (briefed, 0.001h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.243h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.739h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth110 | 0 | 0 | 0 | 2026-12-12T06:41:52+02:00 | 2026-12-12T06:41:52+02:00 | ACTIVE (briefed, 0.007h) ZERO depth≤2 |
| tmp/phase-health146 | 18976 | 18976 | 1 | 2026-12-12T06:42:11+02:00 | 2026-12-12T06:42:11+02:00 | ACTIVE (briefed, 0.002h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.992h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.742h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push210 | 0 | 0 | 0 | 2026-12-12T06:40:55+02:00 | 2026-12-12T06:40:55+02:00 | ACTIVE (briefed, 0.023h) ZERO depth≤2 |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status119 | 5264 | 5264 | 1 | 2026-12-12T06:41:55+02:00 | 2026-12-12T06:41:55+02:00 | ACTIVE (briefed, 0.006h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release120, tmp/phase-photorec22 no dir at snapshot scan.
Endprobe churn: no dir new/gone 30 -> 30 excl. own (listdir only); sibling snapshots identical probe vs endprobe except assets142 audit ABSENT -> PRESENT 30884 logs 3 -> 4.
ASSETS142 sibling audit ABSENT at probe (logs 3 at probe / 4 at endprobe, scratch PRESENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
5 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7659951 B; nonzero `du -sb` total
1366806975 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367129806 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.614h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.992h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.757h old); touch newest 2026-12-11T19:50:13+02:00 (10.868h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:42:18+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE144/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T06:42:18+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE144 tokens
(untouched vs TMPIMAGE144); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.739 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.243 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.742 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:42:18+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.739h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 15.243h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.742h remaining). Live depth≤2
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
status119/release120/hangsynth110/health146/assets142/photorec22/push210/tmpimage145 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE144 hours 13.761/15.266/13.765 at
its probe, TMPIMAGE143 hours 13.784/15.289/13.788, TMPIMAGE142 hours 13.812/15.316/13.816, TMPIMAGE141 hours 13.857/15.361/13.861 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage145.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7659951,
NONZERO_TOTAL_BYTES_DU 1366806975, ALL_PHASE_DU_TOTAL 1367129806,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.739/15.243/13.742,
prior 13.761/15.266/13.765,
prior 13.784/15.289/13.788,
prior 13.812/15.316/13.816,
prior 13.857/15.361/13.861,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status119
tmp/phase-release120 tmp/phase-hangsynth110
tmp/phase-health146 tmp/phase-assets142
tmp/phase-photorec22 tmp/phase-push210
tmp/phase-tmpimage145 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets141
tmp/phase-hangsynth109 tmp/phase-status119,
tmp/stockxbl/xbl.elf,
delta arithmetic 7659951-7712945=-52994,
1366806975-1366859969=-52994, 1367129806-1367182800=-52994,
30-29=1, 7-6=1, 23-23=0,
7967043584, 7968624640, 7971840000, 7979261952, 7990595584, 7992934400,
25835, 20571, 5264, 97805, 25825, 71980, 44811, 18976, 52994, -1581056, -4796416, -12218368, -23552000, -25890816, 10.992, 10.868, 8.757, 11.614,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage145-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage145/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage145-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage145-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage145-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage145-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage145.py`,
`logs/phase-tmpimage145-*.log`.
