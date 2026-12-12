# TMPIMAGE143 audit — `tmp/phase-*` census #143 (REPORT ONLY)

Lane TMPIMAGE143. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage143/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage143-*.log`.
Harness: `scripts/test-tmpimage143.py`.

Sources read: `TMPIMAGE142-AUDIT.md` (31 dirs excl. own, 9 nonzero
7703052 B depth≤2 / 1366850076 B du, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 13.812h /
drivers2 15.316h / pack10 13.816h remaining then at
2026-12-12T06:37:53+02:00, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS140-AUDIT.md` sibling
snapshot-or-absent (PRESENT 48187 B at census probe this lane,
logs 4 at probe / 4 at endprobe, scratch PRESENT; see below).
Primary evidence: `logs/phase-tmpimage143-census.log` (probe
2026-12-12T06:39:33+02:00, cutoff 2026-12-11T06:39:33+02:00;
end listdir re-check in same log 2026-12-12T06:39:34+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status117 audit PRESENT 49481 logs 5 scratch ABSENT;
release118 audit PRESENT 26208 logs 5 scratch ABSENT;
hangsynth109 audit ABSENT logs 0 scratch ABSENT;
shafix74 audit ABSENT logs 4 scratch PRESENT;
assets140 audit PRESENT 48187 logs 4 scratch PRESENT;
pitgate21 audit PRESENT 8601 logs 3 scratch ABSENT;
push209 audit ABSENT logs 0 scratch PRESENT;
tmpimage143 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-assets140 phase-hangsynth109 phase-pitgate21 phase-push209 phase-release118 phase-shafix74 phase-status117 phase-tmpimage143.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed excl. own (assets140 present 33292 B, shafix74 present 476 B, push209 present 7442 B; status117/release118/hangsynth109/pitgate21 no dir at snapshot).
Own `phase-tmpimage143` excluded from counts.
Churn TMPIMAGE142 probe (06:37:53) -> this probe scan (06:39:33):
`phase-assets140`, `phase-push209`, `phase-shafix74` dirs new vs TMPIMAGE142 census;
`phase-assets139`, `phase-hangsynth108`, `phase-health145`, `phase-push208`, `phase-status117`, `phase-stockready25` gone vs TMPIMAGE142 census;
guard trio + ipa + muperfect unchanged;
ASSETS140 audit PRESENT 48187 at probe (logs 4 at probe / 4 at endprobe, scratch PRESENT at scan; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:39:33 -> 06:39:34: no dir new/gone (28 -> 28 excl. own, listdir only);
sibling snapshots unchanged at probe vs endprobe (census log SIBLING ENDPROBE lines).

Disk watch: census-live DF_FREE_LIVE 7971840000 at probe
(census log). TMPIMAGE142 probe token 7979261952, TMPIMAGE141 probe token 7990595584, TMPIMAGE140 probe token 7992934400 carried here in arithmetic.
Arithmetic: 7971840000-7979261952=-7421952
Arithmetic: 7971840000-7990595584=-18755584
Arithmetic: 7971840000-7992934400=-21094400
Live free vs TMPIMAGE142 probe by -7421952 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7971840000 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 21
- NONZERO_TOTAL_BYTES_DEPTH2 7656350
- NONZERO_TOTAL_BYTES_DU 1366803374
- ALL_PHASE_DU_TOTAL 1367126205
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7971840000

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-142 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (21; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage143` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status117/release118/hangsynth109/shafix74/assets140/pitgate21/push209 + own — present as dir at snapshot: 3 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-assets140/shafix74/push209 briefed ACTIVE and present; phase-status117/phase-release118/phase-hangsynth109/phase-pitgate21 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE142

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE142:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE142 census snapshot: `phase-assets139`, `phase-hangsynth108`, `phase-health145`, `phase-push208`, `phase-status117`, `phase-stockready25`.
New at census snapshot scan: `phase-assets140`, `phase-push209`, `phase-shafix74`.
Phase dirs excl. own 31 -> 28 (-3; +3 new -6 gone = -3; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7703052 -> 7656350 (-46702; gone nonzero +87912,
new nonzero +41210 (phase-assets140 33292 + phase-push209 7442 + phase-shafix74 476),
net -46702).
Arithmetic: 7656350-7703052=-46702
Arithmetic: 1366803374-1366850076=-46702
Arithmetic: 1367126205-1367172907=-46702
Arithmetic: 28-31=-3
Arithmetic: 7-9=-2
Arithmetic: 21-22=-1
Arithmetic: 33292+7442+476=41210
Arithmetic: 23131+46332+6023+9933+2493=87912
Arithmetic: 41210-87912=-46702
Arithmetic: 7703052-87912=7615140
Arithmetic: 7615140+41210=7656350
Arithmetic: 1366850076-87912=1366762164
Arithmetic: 1366762164+41210=1366803374
Arithmetic: 1367172907-87912=1367084995
Arithmetic: 1367084995+41210=1367126205
Arithmetic: 33292+11997+1668659+117808+5816676+7442+476=7656350
Arithmetic: 33292+430722241+929689528+117808+6232587+7442+476=1366803374
Arithmetic: 1366803374+322831=1367126205
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 7497332+117808=7615140
Arithmetic: 7615140+87912=7703052
Arithmetic: 1366644356+117808=1366762164
DU nonzero total 1366850076 -> 1366803374 (-46702). All-phase du
total 1367172907 -> 1367126205 (-46702). Zero count 22 -> 21
(depth≤2; gone zero health145 + nonzero assets139/hangsynth108/push208/status117/stockready25, new zero none + nonzero assets140/push209/shafix74).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS140 audit PRESENT 48187 at probe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:39:33. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets140 | 33292 | 33292 | 4 | 2026-12-12T06:39:27+02:00 | 2026-12-12T06:39:27+02:00 | ACTIVE (briefed, 0.001h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.289h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.784h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.946h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.788h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push209 | 7442 | 7442 | 3 | 2026-12-12T06:39:24+02:00 | 2026-12-12T06:39:24+02:00 | ACTIVE (briefed, 0.002h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-shafix74 | 476 | 476 | 1 | 2026-12-12T06:39:02+02:00 | 2026-12-12T06:39:02+02:00 | ACTIVE (briefed, 0.008h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status117, tmp/phase-release118, tmp/phase-hangsynth109, tmp/phase-pitgate21 no dir at snapshot scan.
Endprobe churn: no dir new/gone 28 -> 28 excl. own (listdir only); sibling snapshots identical probe vs endprobe.
ASSETS140 sibling audit PRESENT 48187 at probe (logs 4 at probe / 4 at endprobe, scratch PRESENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 21 depth≤2; briefed-ACTIVE dirs present
3 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7656350 B; nonzero `du -sb` total
1366803374 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367126205 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.569h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.946h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.711h old); touch newest 2026-12-11T19:50:13+02:00 (10.822h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:39:33+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE142/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T06:39:33+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE142 tokens
(untouched vs TMPIMAGE142); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.784 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.289 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.788 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:39:33+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.784h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 15.289h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.788h remaining). Live depth≤2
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
status117/release118/hangsynth109/shafix74/assets140/pitgate21/push209/tmpimage143 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE142 hours 13.812/15.316/13.816 at
its probe, TMPIMAGE141 hours 13.857/15.361/13.861, TMPIMAGE140 hours 13.883/15.387/13.887 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage143.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 21 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7656350,
NONZERO_TOTAL_BYTES_DU 1366803374, ALL_PHASE_DU_TOTAL 1367126205,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.784/15.289/13.788,
prior 13.812/15.316/13.816,
prior 13.857/15.361/13.861,
prior 13.883/15.387/13.887,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status117
tmp/phase-release118 tmp/phase-hangsynth109
tmp/phase-shafix74 tmp/phase-assets140
tmp/phase-pitgate21 tmp/phase-push209
tmp/phase-tmpimage143 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets139
tmp/phase-hangsynth108 tmp/phase-health145
tmp/phase-push208 tmp/phase-stockready25,
tmp/stockxbl/xbl.elf,
delta arithmetic 7656350-7703052=-46702,
1366803374-1366850076=-46702, 1367126205-1367172907=-46702,
28-31=-3, 7-9=-2, 21-22=-1,
7971840000, 7979261952, 7990595584, 7992934400,
41210, 33292, 7442, 476, 87912, 23131, 46332, 6023, 9933, 2493, -46702, -7421952, -18755584, -21094400, 10.946, 10.822, 8.711, 11.569,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage143-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage143/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage143-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage143-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage143-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage143-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage143.py`,
`logs/phase-tmpimage143-*.log`.
