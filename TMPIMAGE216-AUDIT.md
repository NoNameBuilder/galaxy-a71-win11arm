# TMPIMAGE216 audit — `tmp/phase-*` census #216 (REPORT ONLY)
Lane TMPIMAGE216. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage216/` (census script, removed
at end, verified absent).
Logs: `logs/phase-tmpimage216-*.log`.
Harness: `scripts/test-tmpimage216.py`.
Sources read: `TMPIMAGE215-AUDIT.md` (30 dirs excl. own, 6 nonzero
 7675862 B depth≤2 / 1366822886 B du, 24 zero, stale 0,
 stockxbl keeper 4194304 B; HOLD trio fd10 11.661h /
 drivers2 13.165h / pack10 11.665h remaining then at
 2026-12-12T08:46:57+02:00 probe, crossings TODAY
 2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
 drivers2 / 2026-12-12T20:26:51+02:00 pack10,
 conditional 1366644356 B), `ASSETS207-AUDIT.md` sibling
 snapshot-or-absent (PRESENT 30336 B at probe below, logs 9,
 scratch ABSENT).
Primary evidence: `logs/phase-tmpimage216-census.log` (probe
 2026-12-12T08:48:45+02:00, cutoff 2026-12-11T08:48:45+02:00;
 end listdir re-check in same log 2026-12-12T08:48:47+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status166 audit ABSENT logs 1 scratch PRESENT;
release183 audit PRESENT 30738 logs 4 scratch ABSENT;
hangsynth151 audit ABSENT logs 1 scratch PRESENT;
health199 audit PRESENT 22613 logs 16 scratch PRESENT;
assets207 audit PRESENT 30336 logs 9 scratch ABSENT;
photorec35 audit PRESENT 12411 logs 2 scratch PRESENT;
push259 audit ABSENT logs 1 scratch PRESENT;
tmpimage216 audit ABSENT logs 1 scratch PRESENT;
tmpimage215 audit PRESENT 20660 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status166 phase-release183 phase-hangsynth151 phase-health199 phase-assets207 phase-photorec35 phase-push259 phase-tmpimage216.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 5 of 7 briefed slots excl. own (phase-hangsynth151, phase-health199, phase-photorec35, phase-push259, phase-status166 present; phase-assets207, phase-release183 no dir at snapshot).
Own `phase-tmpimage216` excluded from counts.
Churn TMPIMAGE215 probe (2026-12-12T08:46:57+02:00) -> this probe scan (2026-12-12T08:48:45+02:00):
`phase-assets207`, `phase-hangsynth150`, `phase-push258`, `phase-status165` dirs gone vs TMPIMAGE215 census;
`phase-hangsynth151`, `phase-health199`, `phase-photorec35`, `phase-push259`, `phase-status166` dirs new at census snapshot vs TMPIMAGE215 census (next-generation lanes);
guard trio + ipa + muperfect unchanged;
ASSETS207 audit PRESENT 30336 at probe (logs 9, scratch ABSENT) and at endprobe (PRESENT 30336, logs 9, scratch ABSENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T08:48:45+02:00 -> 2026-12-12T08:48:47+02:00: dir list 31 -> 31 excl. own (+0, listdir only, no sizes);
sibling snapshots probe vs endprobe identical (all fields).
Endprobe siblings: status166 audit ABSENT logs 1 scratch PRESENT; release183 audit PRESENT 30738 logs 4 scratch ABSENT; hangsynth151 audit ABSENT logs 1 scratch PRESENT; health199 audit PRESENT 22613 logs 16 scratch PRESENT; assets207 audit PRESENT 30336 logs 9 scratch ABSENT; photorec35 audit PRESENT 12411 logs 2 scratch PRESENT; push259 audit ABSENT logs 1 scratch PRESENT; tmpimage216 audit ABSENT logs 1 scratch PRESENT; tmpimage215 audit PRESENT 20660 logs 6 scratch ABSENT.
Disk watch: census-live DF_FREE_LIVE 7536984064 at probe
(census log). TMPIMAGE215 probe token 7537676288.
Arithmetic: 7536984064-7537676288=-692224
Arithmetic: 7623357-7675862=-52505
Arithmetic: 1366770381-1366822886=-52505
Arithmetic: 1367093212-1367145717=-52505
Arithmetic: 31-30=1
Arithmetic: 6-6=0
Arithmetic: 25-24=1
Arithmetic: 7675862-54962-5760+6301+1916=7623357
Arithmetic: -54962-5760+6301+1916=-52505
Arithmetic: 6301+1916=8217
Arithmetic: 54962+5760=60722
Arithmetic: 11997+1668659+6301+117808+5816676+1916=7623357
Arithmetic: 430722241+929689528+6301+117808+6232587+1916=1366770381
Arithmetic: 1366770381+322831=1367093212
Live free vs TMPIMAGE215 probe by -692224 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7536984064 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7623357
- NONZERO_TOTAL_BYTES_DU 1366770381
- ALL_PHASE_DU_TOTAL 1367093212
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7536984064

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-215 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage216` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status166/release183/hangsynth151/health199/assets207/photorec35/push259 + own — 5 of 7 briefed present at snapshot scan: hangsynth151, health199, photorec35, push259, status166);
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

## Delta vs TMPIMAGE215

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE215:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE215 census scan: `phase-assets207`, `phase-hangsynth150`, `phase-push258`, `phase-status165`.
New at census snapshot scan: `phase-hangsynth151`, `phase-health199`, `phase-photorec35`, `phase-push259`, `phase-status166`.
Changed continuing: guard/ipa/muperfect delta 0.
Phase dirs excl. own 30 -> 31 (+1; +5 new (hangsynth151, health199, photorec35, push259, status166) -4 gone (assets207, hangsynth150, push258, status165) = +1; scan snapshot 31, endprobe 31).
Depth≤2 nonzero total 7675862 -> 7623357 (-52505; gone nonzero -60722 (hangsynth150 54962, status165 5760),
new/changed nonzero +8217 (health199 6301, push259 1916),
gone zero -2 dirs (assets207, push258),
new zero +3 dirs (hangsynth151, photorec35, status166),
guard/ipa/muperfect delta 0,
net -52505).
Arithmetic: 7623357-7675862=-52505
Arithmetic: 1366770381-1366822886=-52505
Arithmetic: 1367093212-1367145717=-52505
Arithmetic: 31-30=1
Arithmetic: 6-6=0
Arithmetic: 25-24=1
Arithmetic: 7675862-54962-5760+6301+1916=7623357
DU nonzero total 1366822886 -> 1366770381 (-52505). All-phase du
total 1367145717 -> 1367093212 (-52505). Zero count 24 -> 25
(depth≤2; gone zero assets207/push258, gone nonzero hangsynth150/status165, new zero hangsynth151/photorec35/status166, new nonzero health199/push259).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS207 audit PRESENT 30336 at probe and at endprobe, scratch ABSENT at both census snapshots; snapshot values above govern. TMPIMAGE215 audit PRESENT at probe (20660 B, logs 6, scratch ABSENT). Status166 audit ABSENT, release183 PRESENT 30738, hangsynth151 ABSENT, health199 PRESENT 22613, photorec35 PRESENT 12411, push259 ABSENT at probe.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T08:48:45+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.544h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.612h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.913h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.161h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.850h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.135h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 11.631h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.819h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.819h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.818h) |
| tmp/phase-hangsynth151 | 0 | 0 | 0 | 2026-12-12T08:48:24+02:00 | 2026-12-12T08:48:24+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.006h) |
| tmp/phase-health199 | 6301 | 6301 | 2 | 2026-12-12T08:47:54+02:00 | 2026-12-12T08:47:54+02:00 | ACTIVE briefed (<24h, 0.014h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.818h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 13.100h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.812h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.813h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.812h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 11.635h remaining) |
| tmp/phase-photorec35 | 0 | 0 | 0 | 2026-12-12T08:47:47+02:00 | 2026-12-12T08:47:47+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.016h) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.465h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.363h) |
| tmp/phase-push259 | 1916 | 1916 | 1 | 2026-12-12T08:48:05+02:00 | 2026-12-12T08:48:05+02:00 | ACTIVE briefed (<24h, 0.011h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.764h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.764h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.763h) |
| tmp/phase-status166 | 0 | 0 | 0 | 2026-12-12T08:47:43+02:00 | 2026-12-12T08:47:43+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.017h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.763h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.976h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.363h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.463h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.773h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-assets207, tmp/phase-release183 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-hangsynth151, tmp/phase-health199, tmp/phase-photorec35, tmp/phase-push259, tmp/phase-status166.
Endprobe churn: +0 31 -> 31 excl. own (listdir only); sibling snapshots probe vs endprobe identical.
ASSETS207 sibling audit PRESENT 30336 at probe and at endprobe (logs 9, scratch ABSENT at both census snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
 5 of 7 briefed slots excl. own at snapshot scan; endprobe 31 excl. own).
Nonzero depth≤2 total 7623357 B; nonzero `du -sb` total
1366770381 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367093212 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (13.722h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (13.100h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(10.865h old); touch newest 2026-12-11T19:50:13+02:00 (12.976h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:48:45+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE215/TMPIMAGE214/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:48:45+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE215 tokens
(untouched vs TMPIMAGE215); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 11.631 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.135 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 11.635 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:48:45+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 11.631h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.135h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 11.635h remaining). Live depth≤2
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
status166/release183/hangsynth151/health199/assets207/photorec35/push259/tmpimage216 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
pack10 guard 20:26:51, checkfix 20:39:06, winhostspec 21:20:57, drivers2 guard 21:56:52) —
re-census then. Prior TMPIMAGE215 hours 11.661/13.165/11.665 at its probe, TMPIMAGE214 hours 11.698/13.202/11.702 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage216.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7623357,
NONZERO_TOTAL_BYTES_DU 1366770381, ALL_PHASE_DU_TOTAL 1367093212,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 11.631/13.135/11.635,
prior 11.661/13.165/11.665,
prior2 11.698/13.202/11.702,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status166
tmp/phase-release183 tmp/phase-hangsynth151
tmp/phase-health199 tmp/phase-assets207
tmp/phase-photorec35 tmp/phase-push259
tmp/phase-tmpimage216
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/phase-hangsynth150 tmp/phase-status165
tmp/phase-push258
tmp/stockxbl/xbl.elf,
delta arithmetic 7623357-7675862=-52505,
1366770381-1366822886=-52505, 1367093212-1367145717=-52505,
31-30=1, 6-6=0, 25-24=1,
7536984064, 7537676288,
-692224, -52505, 13.722, 13.100, 12.976, 10.865,
30738, 22613, 30336, 12411, 20660, 6301, 1916, 54962, 5760,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage216-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage216/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage216-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage216-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage216-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage216-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage216.py`,
`logs/phase-tmpimage216-*.log`.
