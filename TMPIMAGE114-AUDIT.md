# TMPIMAGE114 audit — `tmp/phase-*` census #114 (REPORT ONLY)

Lane TMPIMAGE114. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage114/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage114-*.log`.
Harness: `scripts/test-tmpimage114.py`.

Sources read: `TMPIMAGE113-AUDIT.md` (29 dirs excl. own, 6 nonzero
7625678 B depth≤2 / 1366772702 B du at its snapshot, 23 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.775h /
drivers2 16.279h / pack10 14.779h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS111-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe and endprobe this
lane, logs 5, scratch PRESENT; see below).
Primary evidence: `logs/phase-tmpimage114-census.log` (probe
2026-12-12T05:42:02+02:00, cutoff 2026-12-11T05:42:02+02:00;
end listdir re-check in same log 2026-12-12T05:42:03+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status97 audit ABSENT logs 1 scratch PRESENT;
release94 audit ABSENT logs 1 scratch ABSENT (at scan; PRESENT 27667 logs 1 by endprobe);
hangsynth87 audit ABSENT logs 5 scratch ABSENT;
health123 audit PRESENT 16375 logs 18 scratch ABSENT;
assets111 audit PRESENT 22948 logs 5 scratch PRESENT;
photorec16 audit PRESENT 12183 logs 1 scratch PRESENT;
push189 audit ABSENT logs 0 scratch PRESENT;
tmpimage114 audit ABSENT logs 1 scratch PRESENT (own);
status96 audit PRESENT 44685 logs 5 scratch ABSENT;
release93 audit PRESENT 27626 logs 4 scratch ABSENT;
health122 audit PRESENT 16358 logs 18 scratch ABSENT;
photorec15 audit PRESENT 13211 logs 5 scratch ABSENT;
push188 audit PRESENT 4179 logs 3 scratch ABSENT;
tmpimage113 audit PRESENT 19977 logs 7 scratch ABSENT;
assets110 audit PRESENT 21894 logs 8 scratch ABSENT.
ACTIVE_NAMES phase-status97 phase-release94 phase-hangsynth87 phase-health123 phase-assets111 phase-photorec16 phase-push189 phase-tmpimage114.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed excl. own (status97 present 5524 B;
release94 no dir at snapshot;
hangsynth87 no dir at snapshot;
health123 no dir at snapshot;
assets111 present 16211 B;
photorec16 present 0 B;
push189 present 0 B).
Own `phase-tmpimage114` excluded from counts.
Churn TMPIMAGE113 probe (05:40:07) -> this probe scan (05:42:02):
`phase-photorec16` 0 B, `phase-push189` 0 B,
`phase-status97` 5524 B dirs new vs TMPIMAGE113 census;
`phase-devsess18` 6326 B, `phase-push188` 4212 B, `phase-status96` 0 B gone vs TMPIMAGE113 census;
`phase-assets111` grown 0 B -> 16211 B;
guard trio + ipa + muperfect unchanged;
ASSETS111 audit PRESENT at probe (22948 B, logs 5, scratch PRESENT; sibling snapshot-or-absent).
Churn volatile during census minutes — snapshot only.
Endprobe churn 05:42:02 -> 05:42:03: no dir new/gone (29 -> 29, listdir only);
release94 audit ABSENT -> PRESENT 27667 by endprobe (logs 1, scratch ABSENT).

Disk watch: census-live DF_FREE_LIVE 8147988480 at probe
(census log). TMPIMAGE113 probe token 8161370112, TMPIMAGE112 probe token 8157925376, TMPIMAGE111 probe token 8160088064, TMPIMAGE110 probe token 8168878080, TMPIMAGE109 probe token 8172888064, TMPIMAGE108 probe token 8177037312, TMPIMAGE107 probe token 8185745408, TMPIMAGE106 probe token 8195440640 carried here in arithmetic.
Arithmetic: 8147988480-8161370112=-13381632
Arithmetic: 8147988480-8157925376=-9936896
Arithmetic: 8147988480-8160088064=-12099584
Arithmetic: 8147988480-8168878080=-20889600
Arithmetic: 8147988480-8172888064=-24899584
Arithmetic: 8147988480-8177037312=-29048832
Arithmetic: 8147988480-8185745408=-37756928
Arithmetic: 8147988480-8195440640=-47452160
Live free below TMPIMAGE113 probe by 13381632 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8147988480 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7636875
- NONZERO_TOTAL_BYTES_DU 1366783899
- ALL_PHASE_DU_TOTAL 1367106730
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8147988480

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-113 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage114` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status97/release94/hangsynth87/health123/assets111/photorec16/push189 + own — present as dir at snapshot: 4 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa,
not briefed ACTIVE this lane; phase-assets111 now briefed ACTIVE this lane).

## Delta vs TMPIMAGE113

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE113:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE113 census snapshot: `phase-devsess18` 6326,
`phase-push188` 4212, `phase-status96` 0.
New at census snapshot scan: `phase-photorec16` 0, `phase-push189` 0, `phase-status97` 5524.
Grown: `phase-assets111` 0 -> 16211.
Phase dirs excl. own 29 -> 29 (+3 new -3 gone = 0; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7625678 -> 7636875 (+11197; new/grown nonzero +21735,
gone nonzero -10538,
net +11197).
Arithmetic: 5524+16211=21735
Arithmetic: 6326+4212=10538
Arithmetic: 21735-10538=11197
Arithmetic: 7636875-7625678=11197
Arithmetic: 1366783899-1366772702=11197
Arithmetic: 1367106730-1367095533=11197
Arithmetic: 29-29=0
Arithmetic: 6-6=0
Arithmetic: 23-23=0
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 16211+5524+11997+1668659+117808+5816676=7636875
Arithmetic: 16211+5524+430722241+929689528+117808+6232587=1366783899
Arithmetic: 1366783899+322831=1367106730
DU nonzero total 1366772702 -> 1366783899 (+11197). All-phase du
total 1367095533 -> 1367106730 (+11197). Zero count 23 -> 23
(depth≤2; new zero photorec16/push189, gone zero status96, assets111 zero->nonzero, other zero unchanged, new nonzero status97, gone nonzero devsess18/push188).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:42:02. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets111 | 16211 | 16211 | 2 | 2026-12-12T05:42:01+02:00 | 2026-12-12T05:42:01+02:00 | ACTIVE (briefed) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.247h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.743h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.988h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.747h remaining) |
| tmp/phase-photorec16 | 0 | 0 | 0 | 2026-12-12T05:41:51+02:00 | 2026-12-12T05:41:51+02:00 | ACTIVE ZERO (briefed) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push189 | 0 | 0 | 0 | 2026-12-12T05:41:04+02:00 | 2026-12-12T05:41:04+02:00 | ACTIVE ZERO (briefed) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status97 | 5524 | 5524 | 1 | 2026-12-12T05:41:53+02:00 | 2026-12-12T05:41:53+02:00 | ACTIVE (briefed) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release94, tmp/phase-hangsynth87, tmp/phase-health123 no dir at snapshot scan.
Endprobe churn: no dir change 29 -> 29 (listdir only); release94 audit ABSENT -> PRESENT 27667 by endprobe.
ASSETS111 sibling audit PRESENT at probe (22948 B, logs 5, scratch PRESENT); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
4 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7636875 B; nonzero `du -sb` total
1366783899 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367106730 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (10.610h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.988h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.753h old); touch newest 2026-12-11T19:50:13+02:00 (9.864h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:42:02+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE113/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:42:02 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE113 tokens
(untouched vs TMPIMAGE113); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.743 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.247 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.747 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:42:02+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.743h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.247h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.747h). Live depth≤2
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
status97/release94/hangsynth87/health123/assets111/photorec16/push189/tmpimage114/status96 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE113 hours 14.775/16.279/14.779 at
its probe, TMPIMAGE112 hours 14.801/16.306/14.805 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage114.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7636875,
NONZERO_TOTAL_BYTES_DU 1366783899, ALL_PHASE_DU_TOTAL 1367106730,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.743/16.247/14.747,
prior 14.775/16.279/14.779,
prior 14.801/16.306/14.805,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status97
tmp/phase-release94 tmp/phase-hangsynth87
tmp/phase-health123 tmp/phase-assets111
tmp/phase-photorec16 tmp/phase-push189
tmp/phase-tmpimage114 tmp/phase-tmpimage113
tmp/phase-status96 tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/stockxbl/xbl.elf,
delta arithmetic 7636875-7625678=11197,
1366783899-1366772702=11197, 1367106730-1367095533=11197,
29-29=0, 6-6=0, 23-23=0,
5524+16211=21735, 6326+4212=10538, 21735-10538=11197,
8147988480, 8161370112, 8157925376, 8160088064, 8168878080, 8172888064, 8177037312, 8185745408, 8195440640,
44685, 27626, 16375, 27667, 16358, 22948, 13211, 12183, 4179, 19977, 21894, 5524, 16211, 21735, 10538, 11197, -13381632, 9.988, 9.864, 7.753, 10.610,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage114-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage114/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage114-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage114-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage114-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage114-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage114.py`,
`logs/phase-tmpimage114-*.log`.
