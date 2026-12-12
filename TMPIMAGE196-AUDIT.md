# TMPIMAGE196 audit — `tmp/phase-*` census #196 (REPORT ONLY)

Lane TMPIMAGE196. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage196/` (census script, removed
at end, verified absent; project scratch ABSENT at endprobe).
Logs: `logs/phase-tmpimage196-*.log`.
Harness: `scripts/test-tmpimage196.py`.

Sources read: `TMPIMAGE195-AUDIT.md` (29 dirs excl. own, 6 nonzero
7622099 B depth≤2 / 1366769123 B du, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 12.282h /
drivers2 13.786h / pack10 12.286h remaining then at
2026-12-12T08:09:41+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS188-AUDIT.md` sibling
snapshot-or-absent (PRESENT at probe 26088 B, logs 9, scratch ABSENT, PRESENT at endprobe 26088 B, logs 9, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage196-census.log` (probe
 2026-12-12T08:11:55+02:00, cutoff 2026-12-11T08:11:55+02:00;
 end listdir re-check in same log 2026-12-12T08:11:55+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status151 audit PRESENT 56646 logs 5 scratch ABSENT;
release165 audit PRESENT 29475 logs 5 scratch ABSENT;
hangsynth139 audit ABSENT logs 4 scratch ABSENT;
health183 audit PRESENT 21539 logs 19 scratch ABSENT;
assets188 audit PRESENT 26088 logs 9 scratch ABSENT;
phoneready33 audit PRESENT 10698 logs 7 scratch ABSENT;
push244 audit ABSENT logs 1 scratch PRESENT;
tmpimage196 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status151 phase-release165 phase-hangsynth139 phase-health183 phase-assets188 phase-phoneready33 phase-push244 phase-tmpimage196.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 1 of 7 briefed slots excl. own (push244 present; status151/release165/hangsynth139/health183/assets188/phoneready33 no dir at snapshot).
Own `phase-tmpimage196` excluded from counts.
Churn TMPIMAGE195 probe (08:09:41) -> this probe scan (08:11:55):
`phase-assets188`, `phase-photorec31`, `phase-status151` dirs gone vs TMPIMAGE195 census;
`phase-assets189`, `phase-health184`, `phase-push244` dirs new at census snapshot vs TMPIMAGE195 census;
guard trio + ipa + muperfect unchanged;
ASSETS188 audit PRESENT at probe (26088 B, logs 9, scratch ABSENT) and at endprobe (26088 B, logs 9, scratch ABSENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only (briefed sibling dirs status151/release165/hangsynth139/health183 present at pre-census listdir ~08:11, gone by scan 08:11:55; assets189/health184 new).
Endprobe churn 08:11:55 -> 08:11:55: dir list unchanged (29 -> 29 excl. own, listdir only, no new/gone);
sibling snapshots probe vs endprobe differ only in log counts (SIBLING_IDENTICAL False in census log: release165 logs 5 -> 6, hangsynth139 logs 4 -> 6 at endprobe).
Endprobe siblings: status151 PRESENT 56646 logs 5; release165 PRESENT 29475 logs 6; hangsynth139 ABSENT logs 6; health183 PRESENT 21539 logs 19; assets188 PRESENT 26088 logs 9; phoneready33 PRESENT 10698 logs 7; push244 ABSENT logs 1; tmpimage196 ABSENT logs 1.

Disk watch: census-live DF_FREE_LIVE 7655653376 at probe
(census log). TMPIMAGE195 probe token 7659597824, TMPIMAGE194 probe token 7668420608, TMPIMAGE193 probe token 7670980608, TMPIMAGE192 probe token 7678676992, TMPIMAGE191 probe token 7659601920, TMPIMAGE190 probe token 7688757248, TMPIMAGE189 probe token 7702106112, TMPIMAGE188 probe token 7712190464, TMPIMAGE187 probe token 7719309312, TMPIMAGE186 probe token 7721402368, TMPIMAGE185 probe token 7729848320, TMPIMAGE184 probe token 7729963008, TMPIMAGE183 probe token 7738093568, TMPIMAGE182 probe token 7739711488, TMPIMAGE181 probe token 7757783040, TMPIMAGE180 probe token 7763193856 carried here in arithmetic.
Arithmetic: 7655653376-7659597824=-3944448
Arithmetic: 7655653376-7668420608=-12767232
Arithmetic: 7655653376-7670980608=-15327232
Arithmetic: 7655653376-7678676992=-23023616
Arithmetic: 7655653376-7659601920=-3948544
Arithmetic: 7655653376-7688757248=-33103872
Arithmetic: 7655653376-7702106112=-46452736
Arithmetic: 7655653376-7712190464=-56537088
Arithmetic: 7655653376-7719309312=-63655936
Arithmetic: 7655653376-7721402368=-65748992
Arithmetic: 7655653376-7729848320=-74194944
Arithmetic: 7655653376-7729963008=-74309632
Arithmetic: 7655653376-7738093568=-82440192
Arithmetic: 7655653376-7739711488=-84058112
Arithmetic: 7655653376-7757783040=-102129664
Arithmetic: 7655653376-7763193856=-107540480
Live free vs TMPIMAGE195 probe by -3944448 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7655653376 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7615140
- NONZERO_TOTAL_BYTES_DU 1366762164
- ALL_PHASE_DU_TOTAL 1367084995
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7655653376

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-195 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2, and briefed present push244 zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage196` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status151/release165/hangsynth139/health183/assets188/phoneready33/push244 + own — push244 present, status151/release165/hangsynth139/health183/assets188/phoneready33 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-assets189, phase-health184).

## Delta vs TMPIMAGE195

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE195:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE195 census scan: `phase-assets188`, `phase-photorec31`, `phase-status151`.
New at census snapshot scan: `phase-assets189`, `phase-health184`, `phase-push244`.
Changed continuing: guard/ipa/muperfect delta 0; no continuing nonzero dir size changed.
Phase dirs excl. own 29 -> 29 (+0; +3 new (assets189, health184, push244) -3 gone (assets188, photorec31, status151) = +0; scan snapshot 29, endprobe 29).
Depth≤2 nonzero total 7622099 -> 7615140 (-6959; gone nonzero -6959 (3395 (phase-assets188) + 3564 (phase-status151)),
new nonzero +0,
changed continuing +0,
gone zero -1 dir (phase-photorec31),
new zero +3 dirs (phase-assets189, phase-health184, phase-push244),
guard/ipa/muperfect delta 0,
net -6959).
Arithmetic: 7615140-7622099=-6959
Arithmetic: 1366762164-1366769123=-6959
Arithmetic: 1367084995-1367091954=-6959
Arithmetic: 29-29=0
Arithmetic: 4-6=-2
Arithmetic: 25-23=2
Arithmetic: 7622099-6959=7615140
Arithmetic: -6959+0=-6959
Arithmetic: 3395+3564=6959
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
DU nonzero total 1366769123 -> 1366762164 (-6959). All-phase du
total 1367091954 -> 1367084995 (-6959). Zero count 23 -> 25
(depth≤2; gone zero photorec31, new zero assets189/health184/push244, gone nonzero assets188/status151).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS188 audit PRESENT at probe and at endprobe, scratch ABSENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 08:11:55. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.930h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.998h) |
| tmp/phase-assets189 | 0 | 0 | 0 | 2026-12-12T08:11:51+02:00 | 2026-12-12T08:11:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.001h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.299h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.547h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.235h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.749h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.245h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.205h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.205h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.204h) |
| tmp/phase-health184 | 0 | 0 | 0 | 2026-12-12T08:11:47+02:00 | 2026-12-12T08:11:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.002h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.204h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.486h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.198h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.199h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.198h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.249h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.851h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.749h) |
| tmp/phase-push244 | 0 | 0 | 0 | 2026-12-12T08:10:41+02:00 | 2026-12-12T08:10:41+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.020h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.150h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.150h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.149h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.149h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.362h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.749h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.849h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.159h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status151 tmp/phase-release165 tmp/phase-hangsynth139 tmp/phase-health183 tmp/phase-assets188 tmp/phase-phoneready33 no dir at snapshot scan.
Endprobe churn: +0 29 -> 29 excl. own (listdir only, no new/gone); sibling snapshots probe vs endprobe differ only in log counts (SIBLING_IDENTICAL False in census log).
ASSETS188 sibling audit PRESENT at probe and at endprobe (26088 B, logs 9 -> 9, scratch ABSENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
 1 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7615140 B; nonzero `du -sb` total
 1366762164 B (fd10 + drivers2 deep trees dominate; muperfect
 du 322831 below depth2 excluded from nonzero-depth2 total —
 incl. it all-phase du total 1367084995 B). Oldest dir is
 phase-drivers2 2026-12-11T19:05:26+02:00 (13.108h old);
 oldest depth≤2 newest
 (excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.486h old);
 drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
 (10.251h old); touch newest 2026-12-11T19:50:13+02:00 (12.362h old);
 every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:11:55+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE195/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:11:55+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE195 tokens
(untouched vs TMPIMAGE195); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.245 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.749 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.249 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:11:55+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.245h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.749h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.249h remaining). Live depth≤2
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
status151/release165/hangsynth139/health183/assets188/phoneready33/push244/tmpimage196 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE195 hours 12.282/13.786/12.286 at its probe, TMPIMAGE194 hours 12.323/13.827/12.327, TMPIMAGE193 hours 12.354/13.858/12.358, TMPIMAGE192 hours 12.405/13.909/12.409, TMPIMAGE191 hours 12.441/13.945/12.445, TMPIMAGE190 hours 12.464/13.969/12.468, TMPIMAGE189 hours 12.499/14.003/12.502, TMPIMAGE188 hours 12.540/14.044/12.544, TMPIMAGE187 hours 12.565/14.069/12.569, TMPIMAGE186 hours 12.606/14.110/12.610, TMPIMAGE185 hours 12.631/14.135/12.635, TMPIMAGE184 hours 12.668/14.172/12.672, TMPIMAGE183 hours 12.696/14.200/12.700 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage196.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7615140,
NONZERO_TOTAL_BYTES_DU 1366762164, ALL_PHASE_DU_TOTAL 1367084995,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.245/13.749/12.249,
prior 12.282/13.786/12.286,
prior 12.323/13.827/12.327,
prior 12.354/13.858/12.358,
prior 12.405/13.909/12.409,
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
ACTIVE dirname tokens tmp/phase-status151
tmp/phase-release165 tmp/phase-hangsynth139
tmp/phase-health183 tmp/phase-assets188
tmp/phase-phoneready33 tmp/phase-push244
tmp/phase-tmpimage196
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets189 tmp/phase-health184 tmp/phase-push244
tmp/phase-assets188 tmp/phase-photorec31 tmp/phase-status151
tmp/stockxbl/xbl.elf,
delta arithmetic 7615140-7622099=-6959,
1366762164-1366769123=-6959, 1367084995-1367091954=-6959,
29-29=0, 4-6=-2, 25-23=2,
7655653376, 7659597824, 7668420608, 7670980608, 7678676992, 7659601920, 7688757248, 7702106112, 7712190464, 7719309312, 7721402368, 7729848320, 7729963008, 7738093568, 7739711488, 7757783040, 7763193856,
-6959, -3944448,
13.108, 12.486, 12.362, 10.251,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage196-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage196/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage196-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage196-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage196-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage196-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage196.py`,
`logs/phase-tmpimage196-*.log`.
