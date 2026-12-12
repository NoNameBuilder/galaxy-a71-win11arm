# TMPIMAGE144 audit — `tmp/phase-*` census #144 (REPORT ONLY)

Lane TMPIMAGE144. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage144/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage144-*.log`.
Harness: `scripts/test-tmpimage144.py`.

Sources read: `TMPIMAGE143-AUDIT.md` (28 dirs excl. own, 7 nonzero
7656350 B depth≤2 / 1366803374 B du, 21 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 13.784h /
drivers2 15.289h / pack10 13.788h remaining then at
2026-12-12T06:39:33+02:00, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS141-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe this lane,
logs 3 at probe / 3 at endprobe, scratch PRESENT; see below).
Primary evidence: `logs/phase-tmpimage144-census.log` (probe
2026-12-12T06:40:56+02:00, cutoff 2026-12-11T06:40:56+02:00;
end listdir re-check in same log 2026-12-12T06:40:57+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status118 audit PRESENT 43891 logs 1 scratch ABSENT;
release119 audit PRESENT 27975 logs 2 scratch ABSENT;
hangsynth109 audit ABSENT logs 1 scratch PRESENT;
health146 audit ABSENT logs 2 scratch PRESENT;
assets141 audit ABSENT logs 3 scratch PRESENT;
devsess24 audit PRESENT 18622 logs 7 scratch ABSENT;
push209 audit PRESENT 4480 logs 3 scratch ABSENT;
tmpimage144 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-assets141 phase-devsess24 phase-hangsynth109 phase-health146 phase-push209 phase-release119 phase-status118 phase-tmpimage144.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed excl. own (assets141 present 25825 B, hangsynth109 present 71980 B, health146 present 0 B; status118/release119/devsess24/push209 no dir at snapshot).
Own `phase-tmpimage144` excluded from counts.
Churn TMPIMAGE143 probe (06:39:33) -> this probe scan (06:40:56):
`phase-assets141`, `phase-hangsynth109`, `phase-health146`, `phase-push210` dirs new vs TMPIMAGE143 census;
`phase-assets140`, `phase-push209`, `phase-shafix74` gone vs TMPIMAGE143 census;
guard trio + ipa + muperfect unchanged;
ASSETS141 audit ABSENT at probe (logs 3 at probe / 3 at endprobe, scratch PRESENT at scan; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:40:56 -> 06:40:57: no dir new/gone (29 -> 29 excl. own, listdir only);
sibling snapshots unchanged at probe vs endprobe except release119 logs 2 -> 3 (audit size unchanged 27975, scratch ABSENT at both; census log SIBLING ENDPROBE lines).

Disk watch: census-live DF_FREE_LIVE 7968624640 at probe
(census log). TMPIMAGE143 probe token 7971840000, TMPIMAGE142 probe token 7979261952, TMPIMAGE141 probe token 7990595584, TMPIMAGE140 probe token 7992934400 carried here in arithmetic.
Arithmetic: 7968624640-7971840000=-3215360
Arithmetic: 7968624640-7979261952=-10637312
Arithmetic: 7968624640-7990595584=-21970944
Arithmetic: 7968624640-7992934400=-24309760
Live free vs TMPIMAGE143 probe by -3215360 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7968624640 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7712945
- NONZERO_TOTAL_BYTES_DU 1366859969
- ALL_PHASE_DU_TOTAL 1367182800
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7968624640

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-143 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage144` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status118/release119/hangsynth109/health146/assets141/devsess24/push209 + own — present as dir at snapshot: 3 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-assets141/hangsynth109/health146 briefed ACTIVE and present; phase-status118/phase-release119/phase-devsess24/phase-push209 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE143

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE143:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE143 census snapshot: `phase-assets140`, `phase-push209`, `phase-shafix74`.
New at census snapshot scan: `phase-assets141`, `phase-hangsynth109`, `phase-health146`, `phase-push210`.
Phase dirs excl. own 28 -> 29 (+1; +4 new -3 gone = +1; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7656350 -> 7712945 (+56595; gone nonzero +41210,
new nonzero +97805 (phase-assets141 25825 + phase-hangsynth109 71980, plus zero health146/push210),
net +56595).
Arithmetic: 7712945-7656350=56595
Arithmetic: 1366859969-1366803374=56595
Arithmetic: 1367182800-1367126205=56595
Arithmetic: 29-28=1
Arithmetic: 6-7=-1
Arithmetic: 23-21=2
Arithmetic: 25825+71980=97805
Arithmetic: 33292+7442+476=41210
Arithmetic: 97805-41210=56595
Arithmetic: 7656350-41210=7615140
Arithmetic: 7615140+97805=7712945
Arithmetic: 1366803374-41210=1366762164
Arithmetic: 1366762164+97805=1366859969
Arithmetic: 1367126205-41210=1367084995
Arithmetic: 1367084995+97805=1367182800
Arithmetic: 25825+11997+1668659+71980+117808+5816676=7712945
Arithmetic: 25825+430722241+929689528+71980+117808+6232587=1366859969
Arithmetic: 1366859969+322831=1367182800
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 7497332+117808=7615140
Arithmetic: 7615140+41210=7656350
Arithmetic: 1366644356+117808=1366762164
DU nonzero total 1366803374 -> 1366859969 (+56595). All-phase du
total 1367126205 -> 1367182800 (+56595). Zero count 21 -> 23
(depth≤2; gone nonzero assets140/push209/shafix74, new zero health146/push210 + nonzero assets141/hangsynth109).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS141 audit ABSENT at probe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:40:56. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets141 | 25825 | 25825 | 2 | 2026-12-12T06:40:56+02:00 | 2026-12-12T06:40:56+02:00 | ACTIVE (briefed, 0.000h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.266h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.761h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth109 | 71980 | 71980 | 2 | 2026-12-12T06:40:26+02:00 | 2026-12-12T06:40:26+02:00 | ACTIVE (briefed, 0.008h) |
| tmp/phase-health146 | 0 | 0 | 0 | 2026-12-12T06:40:55+02:00 | 2026-12-12T06:40:55+02:00 | ACTIVE (briefed, 0.000h) ZERO depth≤2 |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.969h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.765h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push210 | 0 | 0 | 0 | 2026-12-12T06:40:55+02:00 | 2026-12-12T06:40:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status118, tmp/phase-release119, tmp/phase-devsess24, tmp/phase-push209 no dir at snapshot scan.
Endprobe churn: no dir new/gone 29 -> 29 excl. own (listdir only); sibling snapshots identical probe vs endprobe except release119 logs 2 -> 3.
ASSETS141 sibling audit ABSENT at probe (logs 3 at probe / 3 at endprobe, scratch PRESENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
3 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7712945 B; nonzero `du -sb` total
1366859969 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367182800 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.592h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.969h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.734h old); touch newest 2026-12-11T19:50:13+02:00 (10.845h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:40:56+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE143/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T06:40:56+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE143 tokens
(untouched vs TMPIMAGE143); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.761 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.266 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.765 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:40:56+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.761h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 15.266h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.765h remaining). Live depth≤2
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
status118/release119/hangsynth109/health146/assets141/devsess24/push209/tmpimage144 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE143 hours 13.784/15.289/13.788 at
its probe, TMPIMAGE142 hours 13.812/15.316/13.816, TMPIMAGE141 hours 13.857/15.361/13.861 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage144.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7712945,
NONZERO_TOTAL_BYTES_DU 1366859969, ALL_PHASE_DU_TOTAL 1367182800,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.761/15.266/13.765,
prior 13.784/15.289/13.788,
prior 13.812/15.316/13.816,
prior 13.857/15.361/13.861,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status118
tmp/phase-release119 tmp/phase-hangsynth109
tmp/phase-health146 tmp/phase-assets141
tmp/phase-devsess24 tmp/phase-push209
tmp/phase-tmpimage144 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets140
tmp/phase-shafix74 tmp/phase-push210,
tmp/stockxbl/xbl.elf,
delta arithmetic 7712945-7656350=56595,
1366859969-1366803374=56595, 1367182800-1367126205=56595,
29-28=1, 6-7=-1, 23-21=2,
7968624640, 7971840000, 7979261952, 7990595584, 7992934400,
97805, 25825, 71980, 41210, 33292, 7442, 476, 56595, -3215360, -10637312, -21970944, -24309760, 10.969, 10.845, 8.734, 11.592,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage144-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage144/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage144-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage144-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage144-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage144-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage144.py`,
`logs/phase-tmpimage144-*.log`.
