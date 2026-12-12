# TMPIMAGE206 audit — `tmp/phase-*` census #206 (REPORT ONLY)

Lane TMPIMAGE206. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage206/` (census script, removed
at end, verified absent; project scratch ABSENT at endprobe where noted below for siblings).
Logs: `logs/phase-tmpimage206-*.log`.
Harness: `scripts/test-tmpimage206.py`.

Sources read: `TMPIMAGE205-AUDIT.md` (30 dirs excl. own, 6 nonzero
 7647313 B depth≤2 / 1366794337 B du, 24 zero, stale 0,
 stockxbl keeper 4194304 B; HOLD trio fd10 11.994h /
 drivers2 13.498h / pack10 11.998h remaining then at
 2026-12-12T08:26:57+02:00 probe, crossings TODAY
 2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
 drivers2 / 2026-12-12T20:26:51+02:00 pack10,
 conditional 1366644356 B), `ASSETS199-AUDIT.md` sibling
 snapshot-or-absent (PRESENT at probe 23508 B, logs 9, scratch ABSENT, PRESENT at endprobe 23508 B, logs 9, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage206-census.log` (probe
 2026-12-12T08:28:46+02:00, cutoff 2026-12-11T08:28:46+02:00;
 end listdir re-check in same log 2026-12-12T08:28:47+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count):
status159 audit PRESENT 51102 logs 1 scratch PRESENT;
release175 audit PRESENT 30086 logs 1 scratch PRESENT;
hangsynth146 audit ABSENT logs 1 scratch ABSENT;
shafix84 audit ABSENT logs 0 scratch ABSENT;
assets199 audit PRESENT 23508 logs 9 scratch ABSENT;
phoneready35 audit PRESENT 11131 logs 2 scratch ABSENT;
push252 audit ABSENT logs 0 scratch PRESENT;
tmpimage206 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status159 phase-release175 phase-hangsynth146 phase-shafix84 phase-assets199 phase-phoneready35 phase-push252 phase-tmpimage206.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 3 of 7 briefed slots excl. own (push252, release175, status159 present; assets199, hangsynth146, phoneready35, shafix84 no dir at snapshot).
Own `phase-tmpimage206` excluded from counts.
Churn TMPIMAGE205 probe (2026-12-12T08:26:57+02:00) -> this probe scan (2026-12-12T08:28:46+02:00):
`phase-hangsynth145`, `phase-health192`, `phase-push251`, `phase-release174` dirs gone vs TMPIMAGE205 census;
`phase-push252`, `phase-release175`, `phase-status159` dirs new at census snapshot vs TMPIMAGE205 census;
guard trio + ipa + muperfect unchanged;
ASSETS199 audit PRESENT at probe (23508 B, logs 9, scratch ABSENT) and at endprobe (23508 B, logs 9, scratch ABSENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T08:28:46+02:00 -> 2026-12-12T08:28:47+02:00: dir list 29 -> 29 excl. own (+0, listdir only, no sizes);
sibling snapshots probe vs endprobe identical (all stems identical).
Endprobe siblings: status159 audit PRESENT 51102 logs 1 scratch PRESENT; release175 audit PRESENT 30086 logs 1 scratch PRESENT; hangsynth146 audit ABSENT logs 1 scratch ABSENT; shafix84 audit ABSENT logs 0 scratch ABSENT; assets199 audit PRESENT 23508 logs 9 scratch ABSENT; phoneready35 audit PRESENT 11131 logs 2 scratch ABSENT; push252 audit ABSENT logs 0 scratch PRESENT; tmpimage206 audit ABSENT logs 1 scratch PRESENT.

Disk watch: census-live DF_FREE_LIVE 7554146304 at probe
(census log). TMPIMAGE205 probe token 7591329792, TMPIMAGE204 probe token 7601770496, TMPIMAGE203 probe token 7609696256, TMPIMAGE202 probe token 7616290816, TMPIMAGE201 probe token 7625621504, TMPIMAGE200 probe token 7628812288, TMPIMAGE199 probe token 7632617472, TMPIMAGE198 probe token 7644282880, TMPIMAGE197 probe token 7643394048, TMPIMAGE196 probe token 7655653376, TMPIMAGE195 probe token 7659597824, TMPIMAGE194 probe token 7668420608, TMPIMAGE193 probe token 7670980608, TMPIMAGE192 probe token 7678676992, TMPIMAGE191 probe token 7659601920, TMPIMAGE190 probe token 7688757248, TMPIMAGE189 probe token 7702106112, TMPIMAGE188 probe token 7712190464, TMPIMAGE187 probe token 7719309312, TMPIMAGE186 probe token 7721402368, TMPIMAGE185 probe token 7729848320, TMPIMAGE184 probe token 7729963008, TMPIMAGE183 probe token 7738093568, TMPIMAGE182 probe token 7739711488, TMPIMAGE181 probe token 7757783040, TMPIMAGE180 probe token 7763193856 carried here in arithmetic.
Arithmetic: 7554146304-7591329792=-37183488
Arithmetic: 7554146304-7601770496=-47624192
Arithmetic: 7554146304-7609696256=-55549952
Arithmetic: 7554146304-7616290816=-62144512
Arithmetic: 7554146304-7625621504=-71475200
Arithmetic: 7554146304-7628812288=-74665984
Arithmetic: 7554146304-7632617472=-78471168
Arithmetic: 7554146304-7644282880=-90136576
Arithmetic: 7554146304-7643394048=-89247744
Arithmetic: 7554146304-7655653376=-101507072
Arithmetic: 7554146304-7659597824=-105451520
Arithmetic: 7554146304-7668420608=-114274304
Arithmetic: 7554146304-7670980608=-116834304
Arithmetic: 7554146304-7678676992=-124530688
Arithmetic: 7554146304-7659601920=-105455616
Arithmetic: 7554146304-7688757248=-134610944
Arithmetic: 7554146304-7702106112=-147959808
Arithmetic: 7554146304-7712190464=-158044160
Arithmetic: 7554146304-7719309312=-165163008
Arithmetic: 7554146304-7721402368=-167256064
Arithmetic: 7554146304-7729848320=-175702016
Arithmetic: 7554146304-7729963008=-175816704
Arithmetic: 7554146304-7738093568=-183947264
Arithmetic: 7554146304-7739711488=-185565184
Arithmetic: 7554146304-7757783040=-203636736
Arithmetic: 7554146304-7763193856=-209047552
Arithmetic: 7630036-7647313=-17277
Arithmetic: 1366777060-1366794337=-17277
Arithmetic: 1367099891-1367117168=-17277
Arithmetic: 29-30=-1
Arithmetic: 6-6=0
Arithmetic: 23-24=-1
Arithmetic: 7647313-32173+14896=7630036
Arithmetic: 41+32132=32173
Arithmetic: 8867+6029=14896
Arithmetic: 11997+1668659+117808+5816676+8867+6029=7630036
Arithmetic: 430722241+929689528+117808+6232587+8867+6029=1366777060
Arithmetic: 1366777060+322831=1367099891
Live free vs TMPIMAGE205 probe by -37183488 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7554146304 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7630036
- NONZERO_TOTAL_BYTES_DU 1366777060
- ALL_PHASE_DU_TOTAL 1367099891
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7554146304

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-205 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2, and briefed present push252 zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage206` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status159/release175/hangsynth146/shafix84/assets199/phoneready35/push252 + own — push252/release175/status159 present, hangsynth146/shafix84/assets199/phoneready35 no dir at snapshot);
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

## Delta vs TMPIMAGE205

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE205:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE205 census scan: `phase-hangsynth145`, `phase-health192`, `phase-push251`, `phase-release174`.
New at census snapshot scan: `phase-push252`, `phase-release175`, `phase-status159`.
Changed continuing: guard/ipa/muperfect delta 0.
Phase dirs excl. own 30 -> 29 (-1; +3 new (push252, release175, status159) -4 gone (hangsynth145, health192, push251, release174) = -1; scan snapshot 29, endprobe 29).
Depth≤2 nonzero total 7647313 -> 7630036 (-17277; gone nonzero -32173 (health192 41, release174 32132),
new nonzero +14896 (release175 8867, status159 6029),
changed continuing 0,
gone zero -2 dirs (phase-hangsynth145, phase-push251),
new zero +1 dir (phase-push252),
guard/ipa/muperfect delta 0,
net -17277).
Arithmetic: 7630036-7647313=-17277
Arithmetic: 1366777060-1366794337=-17277
Arithmetic: 1367099891-1367117168=-17277
Arithmetic: 29-30=-1
Arithmetic: 6-6=0
Arithmetic: 23-24=-1
Arithmetic: 7647313-32173+14896=7630036
Arithmetic: 41+32132=32173
DU nonzero total 1366794337 -> 1366777060 (-17277). All-phase du
total 1367117168 -> 1367099891 (-17277). Zero count 24 -> 23
(depth≤2; gone zero hangsynth145/push251, new zero push252, gone nonzero health192/release174, new nonzero release175/status159).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS199 audit PRESENT at probe and at endprobe, scratch ABSENT at both census snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T08:28:46+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.211h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.279h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.580h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.828h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.516h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.468h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 11.964h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.486h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.486h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.485h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.485h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.767h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.479h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.480h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.479h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 11.968h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.132h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.030h) |
| tmp/phase-push252 | 0 | 0 | 0 | 2026-12-12T08:28:18+02:00 | 2026-12-12T08:28:18+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.008h) |
| tmp/phase-release175 | 8867 | 8867 | 1 | 2026-12-12T08:28:40+02:00 | 2026-12-12T08:28:40+02:00 | ACTIVE briefed (<24h, 0.002h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.431h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.431h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.430h) |
| tmp/phase-status159 | 6029 | 6029 | 1 | 2026-12-12T08:27:55+02:00 | 2026-12-12T08:27:55+02:00 | ACTIVE briefed (<24h, 0.014h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.430h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.643h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.030h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.130h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.440h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-assets199 tmp/phase-hangsynth146 tmp/phase-phoneready35 tmp/phase-shafix84 no dir at snapshot scan.
Endprobe churn: +0 29 -> 29 excl. own (listdir only); sibling snapshots probe vs endprobe identical.
ASSETS199 sibling audit PRESENT at probe and at endprobe (23508 B, logs 9, scratch ABSENT at both census snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
 3 of 7 briefed slots excl. own at snapshot scan; endprobe 29 excl. own).
Nonzero depth≤2 total 7630036 B; nonzero `du -sb` total
 1366777060 B (fd10 + drivers2 deep trees dominate; muperfect
 du 322831 below depth2 excluded from nonzero-depth2 total —
 incl. it all-phase du total 1367099891 B). Oldest dir is
 phase-drivers2 2026-12-11T19:05:26+02:00 (13.389h old);
 oldest depth≤2 newest
 (excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.767h old);
 drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
 (10.532h old); touch newest 2026-12-11T19:50:13+02:00 (12.643h old);
 every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:28:46+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE205/TMPIMAGE204/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:28:46+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE205 tokens
(untouched vs TMPIMAGE205); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 11.964 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.468 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 11.968 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:28:46+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 11.964h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.468h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 11.968h remaining). Live depth≤2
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
status159/release175/hangsynth146/shafix84/assets199/phoneready35/push252/tmpimage206 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE205 hours 11.994/13.498/11.998 at its probe, TMPIMAGE204 hours 12.023/13.527/12.027, TMPIMAGE203 hours 12.059/13.564/12.063, TMPIMAGE202 hours 12.083/13.588/12.087, TMPIMAGE201 hours 12.110/13.614/12.114, TMPIMAGE200 hours 12.138/13.642/12.142 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage206.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7630036,
NONZERO_TOTAL_BYTES_DU 1366777060, ALL_PHASE_DU_TOTAL 1367099891,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 11.964/13.468/11.968,
prior 11.994/13.498/11.998,
prior 12.023/13.527/12.027,
prior 12.059/13.564/12.063,
prior 12.083/13.588/12.087,
prior 12.110/13.614/12.114,
prior 12.138/13.642/12.142,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status159
tmp/phase-release175 tmp/phase-hangsynth146
tmp/phase-shafix84 tmp/phase-assets199
tmp/phase-phoneready35 tmp/phase-push252
tmp/phase-tmpimage206
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-push251
tmp/phase-hangsynth145 tmp/phase-health192 tmp/phase-push251 tmp/phase-release174
tmp/phase-push252 tmp/phase-release175 tmp/phase-status159
tmp/stockxbl/xbl.elf,
delta arithmetic 7630036-7647313=-17277,
1366777060-1366794337=-17277, 1367099891-1367117168=-17277,
29-30=-1, 6-6=0, 23-24=-1,
7554146304, 7591329792, 7601770496, 7609696256, 7616290816, 7625621504, 7628812288, 7632617472, 7644282880, 7643394048, 7655653376, 7659597824, 7668420608, 7670980608, 7678676992, 7659601920, 7688757248, 7702106112, 7712190464, 7719309312, 7721402368, 7729848320, 7729963008, 7738093568, 7739711488, 7757783040, 7763193856,
-37183488, -17277, 13.389, 12.767, 12.643, 10.532,
23508, 51102, 30086, 11131, 8867, 6029, 32132,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage206-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage206/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage206-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage206-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage206-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage206-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage206.py`,
`logs/phase-tmpimage206-*.log`.
