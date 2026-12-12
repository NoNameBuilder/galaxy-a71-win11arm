# TMPIMAGE170 audit — `tmp/phase-*` census #170 (REPORT ONLY)

Lane TMPIMAGE170. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage170/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage170-*.log`.
Harness: `scripts/test-tmpimage170.py`.

Sources read: `TMPIMAGE169-AUDIT.md` (30 dirs excl. own, 6 nonzero
7623541 B depth≤2 / 1366770565 B du, 24 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 13.094h /
drivers2 14.598h / pack10 13.098h remaining then at
2026-12-12T07:20:59+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS162-AUDIT.md` sibling
snapshot-or-absent (PRESENT at probe and at endprobe
this lane, 44835 B logs 9, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage170-census.log` (probe
2026-12-12T07:22:18+02:00, cutoff 2026-12-11T07:22:18+02:00;
end listdir re-check in same log 2026-12-12T07:22:18+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status134 audit PRESENT 47933 logs 2 scratch PRESENT;
release141 audit PRESENT 27254 logs 5 scratch ABSENT;
hangsynth123 audit ABSENT logs 1 scratch PRESENT
(root `HANGSYNTH123-AUDIT.md` ABSENT, acpi audit ABSENT);
health162 audit PRESENT 21583 logs 20 scratch ABSENT;
assets162 audit PRESENT 44835 logs 9 scratch ABSENT;
stocksess29 audit PRESENT 14054 logs 1 scratch ABSENT;
push225 audit ABSENT logs 1 scratch PRESENT;
tmpimage170 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status134 phase-release141 phase-hangsynth123 phase-health162 phase-assets162 phase-stocksess29 phase-push225 phase-tmpimage170.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (hangsynth123 present 0 B, push225 present 0 B, status134 present 5682 B; release141/health162/assets162/stocksess29 no dir at snapshot).
Own `phase-tmpimage170` excluded from counts.
Churn TMPIMAGE169 probe (07:20:59) -> this probe scan (07:22:18):
`phase-assets162`, `phase-health162`, `phase-push224` gone vs TMPIMAGE169 census;
`phase-hangsynth123`, `phase-push225` dirs new at census snapshot vs TMPIMAGE169 census;
guard trio + ipa + muperfect unchanged;
ASSETS162 audit PRESENT at probe (44835 B, logs 9, scratch ABSENT) and at endprobe (same; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:22:18 -> 07:22:18: dir list none (29 -> 29 excl. own, listdir only, no new/gone);
sibling snapshots identical at probe vs endprobe (status134/release141/hangsynth123/health162/assets162/stocksess29/push225/tmpimage170 identical audit/scratch/logs).

Disk watch: census-live DF_FREE_LIVE 7810498560 at probe
(census log). TMPIMAGE169 probe token 7817240576, TMPIMAGE168 probe token 7826722816, TMPIMAGE167 probe token 7827406848, TMPIMAGE166 probe token 7837749248, TMPIMAGE165 probe token 7844392960, TMPIMAGE164 probe token 7852814336, TMPIMAGE163 probe token 7866617856, TMPIMAGE162 probe token 7867883520, ASSETS160 start token 7830740992, ASSETS160 end token 7830122496 carried here in arithmetic.
Arithmetic: 7810498560-7817240576=-6742016
Arithmetic: 7810498560-7826722816=-16224256
Arithmetic: 7810498560-7827406848=-16908288
Arithmetic: 7810498560-7837749248=-27250688
Arithmetic: 7810498560-7844392960=-33894400
Arithmetic: 7810498560-7852814336=-42315776
Arithmetic: 7810498560-7866617856=-56119296
Arithmetic: 7810498560-7867883520=-57384960
Arithmetic: 7810498560-7830740992=-20242432
Arithmetic: 7810498560-7830122496=-19623936
Live free vs TMPIMAGE169 probe by -6742016 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7810498560 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7620822
- NONZERO_TOTAL_BYTES_DU 1366767846
- ALL_PHASE_DU_TOTAL 1367090677
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7810498560

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-169 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage170` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status134/release141/hangsynth123/health162/assets162/stocksess29/push225 + own — status134/hangsynth123/push225 present scratch, release141/health162/assets162/stocksess29 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa; phase-health162 briefed ACTIVE this lane but no dir at snapshot, supersedes health161 dir from TMPIMAGE169; phase-assets162 briefed ACTIVE this lane but no dir at snapshot (gone vs TMPIMAGE169); phase-status134 briefed ACTIVE and present; phase-push225 briefed ACTIVE (supersedes push224) and present; phase-release141 briefed ACTIVE but no dir at snapshot (supersedes release140); phase-hangsynth123 briefed ACTIVE (supersedes hangsynth122) and present; phase-stocksess29 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE169

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE169:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE169 census scan: `phase-assets162`, `phase-health162`, `phase-push224`.
New at census snapshot scan: `phase-hangsynth123`, `phase-push225`.
Changed continuing: none (guard/ipa/muperfect unchanged; remaining continuing dirs zero unchanged); assets162 briefed ACTIVE but dir gone this lane, health162 briefed ACTIVE but dir gone this lane (was new zero dir in TMPIMAGE169), push224 superseded by push225, hangsynth122 superseded by hangsynth123, release140 superseded by release141 (both no dir).
Phase dirs excl. own 30 -> 29 (-1; +2 new -3 gone = -1; scan snapshot 29, endprobe 29).
Depth≤2 nonzero total 7623541 -> 7620822 (-2719; gone nonzero -2719 (phase-assets162 2719),
new nonzero +0,
new zero +0 (phase-hangsynth123 0 + phase-push225 0),
guard/ipa/muperfect delta 0,
net -2719).
Arithmetic: 7620822-7623541=-2719
Arithmetic: 1366767846-1366770565=-2719
Arithmetic: 1367090677-1367093396=-2719
Arithmetic: 29-30=-1
Arithmetic: 5-6=-1
Arithmetic: 24-24=0
Arithmetic: 7623541-2719=7620822
Arithmetic: 1366770565-2719=1366767846
Arithmetic: 1367093396-2719=1367090677
Arithmetic: 11997+1668659+117808+5682+5816676=7620822
Arithmetic: 430722241+929689528+117808+5682+6232587=1366767846
Arithmetic: 1366767846+322831=1367090677
DU nonzero total 1366770565 -> 1366767846 (-2719). All-phase du
total 1367093396 -> 1367090677 (-2719). Zero count 24 -> 24
(depth≤2; gone zero health162/push224, new zero hangsynth123/push225, gone nonzero assets162, new nonzero none).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS162 audit PRESENT at probe and endprobe, scratch ABSENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:22:18. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.103h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.171h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.472h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.720h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.408h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.576h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.072h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.378h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.378h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.377h) |
| tmp/phase-hangsynth123 | 0 | 0 | 0 | 2026-12-12T07:22:03+02:00 | 2026-12-12T07:22:03+02:00 | ACTIVE briefed (<24h, 0.004h; new; depth≤2 zero) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.377h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.659h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.371h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.372h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.371h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.076h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.024h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.922h) |
| tmp/phase-push225 | 0 | 0 | 0 | 2026-12-12T07:22:07+02:00 | 2026-12-12T07:22:07+02:00 | ACTIVE briefed (<24h, 0.003h; new; depth≤2 zero) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.323h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.323h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.322h) |
| tmp/phase-status134 | 5682 | 5682 | 1 | 2026-12-12T07:20:18+02:00 | 2026-12-12T07:20:18+02:00 | ACTIVE briefed (<24h, 0.033h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.322h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.535h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.922h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.022h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.332h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release141, tmp/phase-health162, tmp/phase-assets162, tmp/phase-stocksess29 no dir at snapshot scan.
Endprobe churn: none 29 -> 29 excl. own (listdir only); sibling snapshots identical probe vs endprobe.
ASSETS162 sibling audit PRESENT at probe and at endprobe (44835 B, logs 9, scratch ABSENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7620822 B; nonzero `du -sb` total
1366767846 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367090677 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.281h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.659h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.424h old); touch newest 2026-12-11T19:50:13+02:00 (11.535h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:22:18+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE169/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:22:18+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE169 tokens
(untouched vs TMPIMAGE169); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.072 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.576 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.076 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:22:18+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.072h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.576h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.076h remaining). Live depth≤2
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
status134/release141/hangsynth123/health162/assets162/stocksess29/push225/tmpimage170 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE169 hours 13.094/14.598/13.098 at
its probe, TMPIMAGE168 hours 13.125/14.629/13.129, TMPIMAGE167 hours 13.153/14.657/13.157 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage170.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7620822,
NONZERO_TOTAL_BYTES_DU 1366767846, ALL_PHASE_DU_TOTAL 1367090677,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.072/14.576/13.076,
prior 13.094/14.598/13.098,
prior 13.125/14.629/13.129,
prior 13.153/14.657/13.157,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status134
tmp/phase-release141 tmp/phase-hangsynth123
tmp/phase-health162 tmp/phase-assets162
tmp/phase-stocksess29 tmp/phase-push225
tmp/phase-tmpimage170
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7620822-7623541=-2719,
1366767846-1366770565=-2719, 1367090677-1367093396=-2719,
29-30=-1, 5-6=-1, 24-24=0,
7810498560, 7817240576, 7826722816, 7827406848,
-2719, -6742016,
12.281, 11.659, 11.535, 9.424,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage170-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage170/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage170-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage170-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage170-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage170-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage170.py`,
`logs/phase-tmpimage170-*.log`.
