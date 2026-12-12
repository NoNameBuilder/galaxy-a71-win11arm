# TMPIMAGE192 audit — `tmp/phase-*` census #192 (REPORT ONLY)

Lane TMPIMAGE192. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage192/` (census script, removed
at end, verified absent; project scratch ABSENT at probe and
endprobe snapshots below — own scratch is this census dir itself).
Logs: `logs/phase-tmpimage192-*.log`.
Harness: `scripts/test-tmpimage192.py`.

Sources read: `TMPIMAGE191-AUDIT.md` (31 dirs excl. own, 8 nonzero
7661558 B depth≤2 / 1366808582 B du, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 12.441h /
drivers2 13.945h / pack10 12.445h remaining then at
2026-12-12T08:00:10+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS185-AUDIT.md` sibling
snapshot-or-absent (PRESENT at probe 23099 B, logs 3, scratch PRESENT, PRESENT at endprobe 23099 B, logs 3; see below).
Primary evidence: `logs/phase-tmpimage192-census.log` (probe
 2026-12-12T08:02:17+02:00, cutoff 2026-12-11T08:02:17+02:00;
end listdir re-check in same log 2026-12-12T08:02:18+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status148 audit ABSENT logs 1 scratch PRESENT;
release161 audit ABSENT logs 0 scratch ABSENT;
hangsynth136 audit ABSENT logs 5 scratch ABSENT;
health178 audit PRESENT 23445 logs 20 scratch ABSENT;
assets185 audit PRESENT 23099 logs 3 scratch PRESENT;
stockready35 audit PRESENT 9360 logs 6 scratch ABSENT;
push241 audit ABSENT logs 1 scratch PRESENT;
tmpimage192 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status148 phase-release161 phase-hangsynth136 phase-health178 phase-assets185 phase-stockready35 phase-push241 phase-tmpimage192.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 3 of 7 briefed slots excl. own (assets185/push241/status148 present; hangsynth136/release161/health178/stockready35 no dir at snapshot).
Own `phase-tmpimage192` excluded from counts.
Churn TMPIMAGE191 probe (08:00:10) -> this probe scan (08:02:17):
`phase-assets184`, `phase-health177`, `phase-release160`, `phase-push240`, `phase-status147` dirs gone vs TMPIMAGE191 census;
`phase-assets185`, `phase-push241`, `phase-status148` dirs new at census snapshot vs TMPIMAGE191 census;
`phase-hangsynth136` seen pre-probe (08:02:08 list) but no dir at census snapshot — transient/removed by owner between sightings;
guard trio + ipa + muperfect unchanged;
ASSETS185 audit PRESENT at probe (23099 B, logs 3, scratch PRESENT) and at endprobe (23099 B, logs 3, scratch PRESENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 08:02:17 -> 08:02:18: dir list unchanged (29 -> 29 excl. own, listdir only, no new/gone);
sibling snapshots probe vs endprobe identical (SIBLING_IDENTICAL True in census log logic: audits/logs/scratch all same).

Disk watch: census-live DF_FREE_LIVE 7678676992 at probe
(census log). TMPIMAGE191 probe token 7659601920, TMPIMAGE190 probe token 7688757248, TMPIMAGE189 probe token 7702106112, TMPIMAGE188 probe token 7712190464, TMPIMAGE187 probe token 7719309312, TMPIMAGE186 probe token 7721402368, TMPIMAGE185 probe token 7729848320, TMPIMAGE184 probe token 7729963008, TMPIMAGE183 probe token 7738093568, TMPIMAGE182 probe token 7739711488, TMPIMAGE181 probe token 7757783040, TMPIMAGE180 probe token 7763193856 carried here in arithmetic.
Arithmetic: 7678676992-7659601920=19075072
Arithmetic: 7678676992-7688757248=-10080256
Arithmetic: 7678676992-7702106112=-23429120
Arithmetic: 7678676992-7712190464=-33513472
Arithmetic: 7678676992-7719309312=-40632320
Arithmetic: 7678676992-7721402368=-42725376
Arithmetic: 7678676992-7729848320=-51171328
Arithmetic: 7678676992-7729963008=-51286016
Arithmetic: 7678676992-7738093568=-59416576
Arithmetic: 7678676992-7739711488=-61034496
Arithmetic: 7678676992-7757783040=-79106048
Arithmetic: 7678676992-7763193856=-84516864
Live free vs TMPIMAGE191 probe by 19075072 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7678676992 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7634313
- NONZERO_TOTAL_BYTES_DU 1366781337
- ALL_PHASE_DU_TOTAL 1367104168
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7678676992

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-191 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2, and briefed present all nonzero — status148/assets185/push241 nonzero briefed present).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage192` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status148/release161/hangsynth136/health178/assets185/stockready35/push241 + own — status148/assets185/push241 present, hangsynth136/release161/health178/stockready35 no dir at snapshot);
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

## Delta vs TMPIMAGE191

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE191:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE191 census scan: `phase-assets184`, `phase-health177`, `phase-release160`, `phase-push240`, `phase-status147`.
New at census snapshot scan: `phase-assets185`, `phase-push241`, `phase-status148`.
Changed continuing: guard/ipa/muperfect delta 0; no continuing nonzero dir size changed.
Phase dirs excl. own 31 -> 29 (-2; +3 new (assets185, push241, status148) -5 gone (assets184, health177, release160, push240, status147) = -2; scan snapshot 29, endprobe 29).
Depth≤2 nonzero total 7661558 -> 7634313 (-27245; gone nonzero -46418 (3196 (phase-assets184) + 34987 (phase-release160) + 1323 (phase-push240) + 6912 (phase-status147)),
new nonzero +19173 (3096 (phase-assets185) + 2169 (phase-push241) + 13908 (phase-status148)),
new zero +0B dirs,
changed continuing +0,
gone zero -0 dir (phase-health177 0 B),
guard/ipa/muperfect delta 0,
net -27245).
Arithmetic: 7634313-7661558=-27245
Arithmetic: 1366781337-1366808582=-27245
Arithmetic: 1367104168-1367131413=-27245
Arithmetic: 29-31=-2
Arithmetic: 7-8=-1
Arithmetic: 22-23=-1
Arithmetic: 7661558-27245=7634313
Arithmetic: -46418+19173=-27245
Arithmetic: 19173-46418=-27245
Arithmetic: 3096+2169+13908=19173
Arithmetic: 3196+34987+1323+6912=46418
Arithmetic: 3096+11997+1668659+117808+5816676+2169+13908=7634313
Arithmetic: 3096+430722241+929689528+117808+6232587+2169+13908=1366781337
Arithmetic: 1366781337+322831=1367104168
DU nonzero total 1366808582 -> 1366781337 (-27245). All-phase du
total 1367131413 -> 1367104168 (-27245). Zero count 23 -> 22
(depth≤2; gone nonzero assets184/release160/push240/status147, gone zero health177, new nonzero assets185/push241/status148).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS185 audit PRESENT at probe and at endprobe, scratch PRESENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 08:02:17. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.769h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.837h) |
| tmp/phase-assets185 | 3096 | 3096 | 1 | 2026-12-12T08:01:09+02:00 | 2026-12-12T08:01:09+02:00 | ACTIVE briefed (<24h, 0.019h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.138h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.386h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.074h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.909h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.405h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.044h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.044h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.043h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.043h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.325h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.037h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.038h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.037h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.409h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.690h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.588h) |
| tmp/phase-push241 | 2169 | 2169 | 1 | 2026-12-12T08:01:49+02:00 | 2026-12-12T08:01:49+02:00 | ACTIVE briefed (<24h, 0.007h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.989h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.989h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.988h) |
| tmp/phase-status148 | 13908 | 13908 | 1 | 2026-12-12T08:01:12+02:00 | 2026-12-12T08:01:12+02:00 | ACTIVE briefed (<24h, 0.017h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.988h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.201h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.588h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.688h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.998h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth136 tmp/phase-release161 tmp/phase-health178 tmp/phase-stockready35 no dir at snapshot scan (hangsynth136 seen pre-probe 08:02:08, gone by snapshot).
Endprobe churn: +0 29 -> 29 excl. own (listdir only, no new/gone); sibling snapshots probe vs endprobe identical.
ASSETS185 sibling audit PRESENT at probe and at endprobe (23099 B, logs 3 -> 3, scratch PRESENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
 3 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7634313 B; nonzero `du -sb` total
 1366781337 B (fd10 + drivers2 deep trees dominate; muperfect
 du 322831 below depth2 excluded from nonzero-depth2 total —
 incl. it all-phase du total 1367104168 B). Oldest dir is
 phase-drivers2 2026-12-11T19:05:26+02:00 (12.947h old);
oldest depth≤2 newest
 (excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.325h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
 (10.090h old); touch newest 2026-12-11T19:50:13+02:00 (12.201h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:02:17+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE191/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:02:17+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE191 tokens
(untouched vs TMPIMAGE191); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.405 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.909 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.409 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:02:17+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.405h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.909h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.409h remaining). Live depth≤2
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
status148/release161/hangsynth136/health178/assets185/stockready35/push241/tmpimage192 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE191 hours 12.441/13.945/12.445 at its probe, TMPIMAGE190 hours 12.464/13.969/12.468, TMPIMAGE189 hours 12.499/14.003/12.502, TMPIMAGE188 hours 12.540/14.044/12.544, TMPIMAGE187 hours 12.565/14.069/12.569, TMPIMAGE186 hours 12.606/14.110/12.610, TMPIMAGE185 hours 12.631/14.135/12.635, TMPIMAGE184 hours 12.668/14.172/12.672, TMPIMAGE183 hours 12.696/14.200/12.700 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage192.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7634313,
NONZERO_TOTAL_BYTES_DU 1366781337, ALL_PHASE_DU_TOTAL 1367104168,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.405/13.909/12.409,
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
ACTIVE dirname tokens tmp/phase-status148
tmp/phase-release161 tmp/phase-hangsynth136
tmp/phase-health178 tmp/phase-assets185
tmp/phase-stockready35 tmp/phase-push241
tmp/phase-tmpimage192
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health178 tmp/phase-push241 tmp/phase-status148
tmp/phase-assets184 tmp/phase-health177 tmp/phase-release160 tmp/phase-push240 tmp/phase-status147
tmp/stockxbl/xbl.elf,
delta arithmetic 7634313-7661558=-27245,
1366781337-1366808582=-27245, 1367104168-1367131413=-27245,
29-31=-2, 7-8=-1, 22-23=-1,
7678676992, 7659601920, 7688757248, 7702106112, 7712190464, 7719309312, 7721402368, 7729848320, 7729963008, 7738093568, 7739711488, 7757783040, 7763193856,
-27245, 19075072,
12.947, 12.325, 12.201, 10.090,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage192-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage192/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage192-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage192-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage192-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage192-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage192.py`,
`logs/phase-tmpimage192-*.log`.
