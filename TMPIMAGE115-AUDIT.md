# TMPIMAGE115 audit — `tmp/phase-*` census #115 (REPORT ONLY)

Lane TMPIMAGE115. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage115/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage115-*.log`.
Harness: `scripts/test-tmpimage115.py`.

Sources read: `TMPIMAGE114-AUDIT.md` (29 dirs excl. own, 6 nonzero
7636875 B depth≤2 / 1366783899 B du at its snapshot, 23 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.743h /
drivers2 16.247h / pack10 14.747h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS112-AUDIT.md` sibling
snapshot-or-absent (PRESENT 24997 B at census probe this lane,
logs 8, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage115-census.log` (probe
2026-12-12T05:44:46+02:00, cutoff 2026-12-11T05:44:46+02:00;
end listdir re-check in same log 2026-12-12T05:44:47+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status97 audit PRESENT 47435 logs 5 scratch ABSENT;
release95 audit PRESENT 27934 logs 1 scratch PRESENT;
hangsynth88 audit ABSENT logs 3 scratch ABSENT;
health124 audit PRESENT 17588 logs 18 scratch ABSENT;
shafix68 audit ABSENT logs 3 scratch PRESENT;
assets112 audit PRESENT 24997 logs 8 scratch ABSENT;
phoneready18 audit PRESENT 9529 logs 6 scratch ABSENT;
push190 audit ABSENT logs 0 scratch PRESENT;
tmpimage115 audit ABSENT logs 1 scratch PRESENT (own);
status96 audit PRESENT 44685 logs 5 scratch ABSENT;
release94 audit PRESENT 27691 logs 6 scratch ABSENT;
health123 audit PRESENT 16375 logs 18 scratch ABSENT;
assets111 audit PRESENT 22948 logs 8 scratch ABSENT;
push189 audit PRESENT 4190 logs 3 scratch ABSENT;
tmpimage114 audit PRESENT 19865 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status97 phase-release95 phase-hangsynth88 phase-health124 phase-shafix68 phase-assets112 phase-phoneready18 phase-push190 phase-tmpimage115.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 8 briefed excl. own (status97 no dir at snapshot;
release95 present 4305 B;
hangsynth88 no dir at snapshot;
health124 no dir at snapshot;
shafix68 present 0 B;
assets112 no dir at snapshot;
phoneready18 no dir at snapshot;
push190 present 2652 B).
Own `phase-tmpimage115` excluded from counts.
Churn TMPIMAGE114 probe (05:42:02) -> this probe scan (05:44:46):
`phase-assets113` 4315 B, `phase-push190` 2652 B, `phase-release95` 4305 B, `phase-shafix68` 0 B dirs new vs TMPIMAGE114 census;
`phase-assets111` 16211 B, `phase-photorec16` 0 B, `phase-push189` 0 B, `phase-status97` 5524 B gone vs TMPIMAGE114 census;
guard trio + ipa + muperfect unchanged;
ASSETS112 audit PRESENT at probe (24997 B, logs 8, scratch ABSENT; sibling snapshot-or-absent).
Churn volatile during census minutes — snapshot only.
Pre-run churn note (superseded probe 05:44:11, not primary): `phase-hangsynth88` in initial listdir then gone before its `du`; primary snapshot 05:44:46 absent. `phase-assets113` 0 B at pre-run -> 4315 B at primary.
Endprobe churn 05:44:46 -> 05:44:47: no dir new/gone (29 -> 29 excl. own, listdir only);
sibling snapshots unchanged at endprobe (census log ENDSIBLING lines).

Disk watch: census-live DF_FREE_LIVE 8144433152 at probe
(census log). TMPIMAGE114 probe token 8147988480, TMPIMAGE113 probe token 8161370112, TMPIMAGE112 probe token 8157925376, TMPIMAGE111 probe token 8160088064, TMPIMAGE110 probe token 8168878080, TMPIMAGE109 probe token 8172888064, TMPIMAGE108 probe token 8177037312, TMPIMAGE107 probe token 8185745408, TMPIMAGE106 probe token 8195440640 carried here in arithmetic.
Arithmetic: 8144433152-8147988480=-3555328
Arithmetic: 8144433152-8161370112=-16936960
Arithmetic: 8144433152-8157925376=-13492224
Arithmetic: 8144433152-8160088064=-15654912
Arithmetic: 8144433152-8168878080=-24444928
Arithmetic: 8144433152-8172888064=-28454912
Arithmetic: 8144433152-8177037312=-32604160
Arithmetic: 8144433152-8185745408=-41312256
Arithmetic: 8144433152-8195440640=-51007488
Live free below TMPIMAGE114 probe by 3555328 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8144433152 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7626412
- NONZERO_TOTAL_BYTES_DU 1366773436
- ALL_PHASE_DU_TOTAL 1367096267
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8144433152

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-114 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage115` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status97/release95/hangsynth88/health124/shafix68/assets112/phoneready18/push190 + own — present as dir at snapshot: 3 of 8);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-assets113,
not briefed ACTIVE this lane; phase-assets112 briefed ACTIVE this lane but no dir at snapshot).

## Delta vs TMPIMAGE114

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE114:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE114 census snapshot: `phase-assets111` 16211,
`phase-photorec16` 0, `phase-push189` 0, `phase-status97` 5524.
New at census snapshot scan: `phase-assets113` 4315, `phase-push190` 2652, `phase-release95` 4305, `phase-shafix68` 0.
Phase dirs excl. own 29 -> 29 (+4 new -4 gone = 0; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7636875 -> 7626412 (-10463; new nonzero +11272,
gone nonzero -21735,
net -10463).
Arithmetic: 4315+2652+4305=11272
Arithmetic: 16211+5524=21735
Arithmetic: 11272-21735=-10463
Arithmetic: 7626412-7636875=-10463
Arithmetic: 1366773436-1366783899=-10463
Arithmetic: 1367096267-1367106730=-10463
Arithmetic: 29-29=0
Arithmetic: 7-6=1
Arithmetic: 22-23=-1
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 4315+11997+1668659+117808+5816676+2652+4305=7626412
Arithmetic: 4315+430722241+929689528+117808+6232587+2652+4305=1366773436
Arithmetic: 1366773436+322831=1367096267
DU nonzero total 1366783899 -> 1366773436 (-10463). All-phase du
total 1367106730 -> 1367096267 (-10463). Zero count 23 -> 22
(depth≤2; new zero shafix68, gone zero photorec16/push189, other zero unchanged, new nonzero assets113/push190/release95, gone nonzero assets111/status97).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:44:46. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets113 | 4315 | 4315 | 1 | 2026-12-12T05:44:15+02:00 | 2026-12-12T05:44:15+02:00 | ACTIVE-UNKNOWN (<24h, 0.009h; not briefed) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.202h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.697h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.033h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.701h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push190 | 2652 | 2652 | 1 | 2026-12-12T05:43:45+02:00 | 2026-12-12T05:43:45+02:00 | ACTIVE (briefed) |
| tmp/phase-release95 | 4305 | 4305 | 1 | 2026-12-12T05:43:55+02:00 | 2026-12-12T05:43:55+02:00 | ACTIVE (briefed) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-shafix68 | 0 | 0 | 0 | 2026-12-12T05:44:08+02:00 | 2026-12-12T05:44:08+02:00 | ACTIVE ZERO (briefed) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status97, tmp/phase-hangsynth88, tmp/phase-health124, tmp/phase-assets112, tmp/phase-phoneready18 no dir at snapshot scan.
Endprobe churn: no dir change 29 -> 29 excl. own (listdir only); sibling snapshots unchanged.
ASSETS112 sibling audit PRESENT at probe (24997 B, logs 8, scratch ABSENT); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
3 of 8 excl. own at snapshot scan).
Nonzero depth≤2 total 7626412 B; nonzero `du -sb` total
1366773436 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367096267 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (10.656h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.033h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.798h old); touch newest 2026-12-11T19:50:13+02:00 (9.909h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:44:46+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE114/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:44:46 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE114 tokens
(untouched vs TMPIMAGE114); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.697 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.202 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.701 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:44:46+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.697h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.202h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.701h). Live depth≤2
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
status97/release95/hangsynth88/health124/shafix68/assets112/phoneready18/push190/tmpimage115/assets113 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE114 hours 14.743/16.247/14.747 at
its probe, TMPIMAGE113 hours 14.775/16.279/14.779 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage115.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7626412,
NONZERO_TOTAL_BYTES_DU 1366773436, ALL_PHASE_DU_TOTAL 1367096267,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.697/16.202/14.701,
prior 14.743/16.247/14.747,
prior 14.775/16.279/14.779,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status97
tmp/phase-release95 tmp/phase-hangsynth88
tmp/phase-health124 tmp/phase-shafix68
tmp/phase-assets112 tmp/phase-phoneready18 tmp/phase-push190
tmp/phase-tmpimage115 tmp/phase-assets113
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/stockxbl/xbl.elf,
delta arithmetic 7626412-7636875=-10463,
1366773436-1366783899=-10463, 1367096267-1367106730=-10463,
29-29=0, 7-6=1, 22-23=-1,
4315+2652+4305=11272, 16211+5524=21735, 11272-21735=-10463,
8144433152, 8147988480, 8161370112, 8157925376, 8160088064, 8168878080, 8172888064, 8177037312, 8185745408, 8195440640,
47435, 27934, 17588, 24997, 9529, 44685, 27691, 16375, 22948, 4190, 19865, 4315, 2652, 4305, 16211, 5524, 11272, 21735, -10463, -3555328, 10.033, 9.909, 7.798, 10.656, 0.009,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage115-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage115/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage115-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage115-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage115-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage115-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage115.py`,
`logs/phase-tmpimage115-*.log`.
