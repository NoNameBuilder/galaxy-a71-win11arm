# TMPIMAGE166 audit — `tmp/phase-*` census #166 (REPORT ONLY)

Lane TMPIMAGE166. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage166/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage166-*.log`.
Harness: `scripts/test-tmpimage166.py`.

Sources read: `TMPIMAGE165-AUDIT.md` (30 dirs excl. own, 6 nonzero
7660590 B depth≤2 / 1366807614 B du, 24 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 13.209h /
drivers2 14.713h / pack10 13.213h remaining then at
2026-12-12T07:14:05+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS159-AUDIT.md` sibling
snapshot-or-absent (ABSENT at pre-census ls 2026-12-12T07:15:11+02:00,
PRESENT 41303 B at probe and at endprobe this lane, logs 3, scratch PRESENT; see below).
Primary evidence: `logs/phase-tmpimage166-census.log` (probe
2026-12-12T07:15:41+02:00, cutoff 2026-12-11T07:15:41+02:00;
end listdir re-check in same log 2026-12-12T07:15:42+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status132 audit PRESENT 51965 logs 1 scratch PRESENT;
release138 audit PRESENT 27071 logs 6 scratch ABSENT;
hangsynth120 audit PRESENT acpi/HANGSYNTH120-AUDIT.md 74780 logs 2 scratch PRESENT
(root `HANGSYNTH120-AUDIT.md` ABSENT);
health160 audit PRESENT 20190 logs 16 scratch PRESENT;
assets159 audit PRESENT 41303 logs 3 scratch PRESENT;
devsess28 audit ABSENT logs 2 scratch PRESENT;
push222 audit ABSENT logs 1 scratch PRESENT;
tmpimage166 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status132 phase-release138 phase-hangsynth120 phase-health160 phase-assets159 phase-devsess28 phase-push222 phase-tmpimage166.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
6 of 7 briefed slots excl. own (assets159 present 56402 B, devsess28 present 0 B, hangsynth120 present 39847 B, health160 present 0 B, push222 present 2326 B, status132 present 103974 B; release138 no dir at snapshot).
Own `phase-tmpimage166` excluded from counts.
Churn TMPIMAGE165 probe (07:14:05) -> this probe scan (07:15:41):
`phase-health159` gone vs TMPIMAGE165 census;
`phase-assets159`, `phase-devsess28`, `phase-health160` dirs new at census snapshot vs TMPIMAGE165 census;
guard trio + ipa + muperfect unchanged;
ASSETS159 audit ABSENT at pre-census ls 07:15:11, PRESENT at probe (logs 3, scratch PRESENT) and at endprobe (logs 3, scratch PRESENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:15:41 -> 07:15:42: dir list none (32 -> 32 excl. own, listdir only, no new/gone);
sibling snapshots identical at probe vs endprobe (status132/release138/hangsynth120/health160/assets159/devsess28/push222/tmpimage166 identical audit/logs/scratch).

Disk watch: census-live DF_FREE_LIVE 7837749248 at probe
(census log). TMPIMAGE165 probe token 7844392960, TMPIMAGE164 probe token 7852814336, TMPIMAGE163 probe token 7866617856, TMPIMAGE162 probe token 7867883520 carried here in arithmetic.
Arithmetic: 7837749248-7844392960=-6643712
Arithmetic: 7837749248-7852814336=-15065088
Arithmetic: 7837749248-7866617856=-28868608
Arithmetic: 7837749248-7867883520=-30134272
Live free vs TMPIMAGE165 probe by -6643712 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7837749248 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 32
- NONZERO_PHASE_DIRS_LIVE 8
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7817689
- NONZERO_TOTAL_BYTES_DU 1366964713
- ALL_PHASE_DU_TOTAL 1367287544
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7837749248

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-165 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage166` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status132/release138/hangsynth120/health160/assets159/devsess28/push222 + own — status132/hangsynth120/health160/assets159/devsess28/push222 present scratch, release138 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa; phase-push222 briefed ACTIVE this lane (was unbriefed in TMPIMAGE165, now present 2326 B); phase-status132 briefed ACTIVE and present; phase-release138 briefed ACTIVE but no dir at snapshot; phase-hangsynth120 briefed ACTIVE and present; phase-health160 briefed ACTIVE and present; phase-assets159 briefed ACTIVE and present; phase-devsess28 briefed ACTIVE and present).

## Delta vs TMPIMAGE165

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE165:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE165 census scan: `phase-health159`.
New at census snapshot scan: `phase-assets159`, `phase-devsess28`, `phase-health160`.
Changed continuing: `phase-status132` 5603 -> 103974 (+98371), `phase-push222` 0 -> 2326 (+2326); hangsynth120 unchanged 39847.
Phase dirs excl. own 30 -> 32 (+2; +3 new -1 gone = +2; scan snapshot 32, endprobe 32).
Depth≤2 nonzero total 7660590 -> 7817689 (+157099; gone nonzero -0 (phase-health159 0),
new nonzero +56402 (phase-assets159 56402 + phase-devsess28 0 + phase-health160 0),
continuing changed +100697 (phase-status132 98371 + phase-push222 2326),
guard/ipa/muperfect delta 0,
net +157099).
Arithmetic: 7817689-7660590=157099
Arithmetic: 1366964713-1366807614=157099
Arithmetic: 1367287544-1367130445=157099
Arithmetic: 32-30=2
Arithmetic: 8-6=2
Arithmetic: 24-24=0
Arithmetic: 103974-5603=98371
Arithmetic: 98371+2326=100697
Arithmetic: 56402+100697=157099
Arithmetic: 7660590-0=7660590
Arithmetic: 7660590+56402=7716992
Arithmetic: 7716992+100697=7817689
Arithmetic: 1366807614+56402=1366863016
Arithmetic: 1366863016+100697=1366964713
Arithmetic: 1367130445+56402=1367186847
Arithmetic: 1367186847+100697=1367287544
Arithmetic: 56402+11997+1668659+39847+117808+5816676+2326+103974=7817689
Arithmetic: 430722241+929689528+56402+39847+117808+6232587+2326+103974=1366964713
Arithmetic: 1366964713+322831=1367287544
DU nonzero total 1366807614 -> 1366964713 (+157099). All-phase du
total 1367130445 -> 1367287544 (+157099). Zero count 24 -> 24
(depth≤2; gone zero health159, new zero devsess28/health160, new nonzero assets159/push222-now-nonzero/status132-grown).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS159 audit ABSENT at pre-census ls 07:15:11, PRESENT at probe and endprobe, scratch PRESENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:15:41. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.993h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.061h) |
| tmp/phase-assets159 | 56402 | 56402 | 4 | 2026-12-12T07:15:12+02:00 | 2026-12-12T07:15:12+02:00 | ACTIVE briefed (<24h, 0.008h; new) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.362h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.610h) |
| tmp/phase-devsess28 | 0 | 0 | 0 | 2026-12-12T07:15:09+02:00 | 2026-12-12T07:15:09+02:00 | ACTIVE briefed (<24h, 0.009h; new; depth≤2 zero) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.298h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.686h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.182h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.268h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.268h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.267h) |
| tmp/phase-hangsynth120 | 39847 | 39847 | 1 | 2026-12-12T07:13:03+02:00 | 2026-12-12T07:13:11+02:00 | ACTIVE briefed (<24h, 0.042h) |
| tmp/phase-health160 | 0 | 0 | 0 | 2026-12-12T07:14:49+02:00 | 2026-12-12T07:14:49+02:00 | ACTIVE briefed (<24h, 0.014h; new; depth≤2 zero) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.267h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.548h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.261h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.262h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.260h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.186h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.914h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.812h) |
| tmp/phase-push222 | 2326 | 2326 | 1 | 2026-12-12T07:14:12+02:00 | 2026-12-12T07:14:12+02:00 | ACTIVE briefed (<24h, 0.025h; changed, now nonzero) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.213h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.212h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.212h) |
| tmp/phase-status132 | 103974 | 103974 | 4 | 2026-12-12T07:15:08+02:00 | 2026-12-12T07:15:08+02:00 | ACTIVE briefed (<24h, 0.009h; changed) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.212h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.424h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.812h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.912h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.222h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release138 no dir at snapshot scan.
Endprobe churn: none 32 -> 32 excl. own (listdir only); sibling snapshots identical probe vs endprobe.
ASSETS159 sibling audit ABSENT at pre-census ls 2026-12-12T07:15:11+02:00, PRESENT at probe and at endprobe (logs 3, scratch PRESENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 32 (NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
6 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7817689 B; nonzero `du -sb` total
1366964713 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367287544 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.171h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.548h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.314h old); touch newest 2026-12-11T19:50:13+02:00 (11.424h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:15:41+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE165/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:15:41+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE165 tokens
(untouched vs TMPIMAGE165); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.182 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.686 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.186 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:15:41+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.182h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.686h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.186h remaining). Live depth≤2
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
status132/release138/hangsynth120/health160/assets159/devsess28/push222/tmpimage166 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE165 hours 13.209/14.713/13.213 at
its probe, TMPIMAGE164 hours 13.241/14.745/13.245, TMPIMAGE163 hours 13.275/14.779/13.278 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage166.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 32, NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7817689,
NONZERO_TOTAL_BYTES_DU 1366964713, ALL_PHASE_DU_TOTAL 1367287544,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.182/14.686/13.186,
prior 13.209/14.713/13.213,
prior 13.241/14.745/13.245,
prior 13.275/14.779/13.278,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status132
tmp/phase-release138 tmp/phase-hangsynth120
tmp/phase-health160 tmp/phase-assets159
tmp/phase-devsess28 tmp/phase-push222
tmp/phase-tmpimage166
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health159
tmp/stockxbl/xbl.elf,
delta arithmetic 7817689-7660590=157099,
1366964713-1366807614=157099, 1367287544-1367130445=157099,
32-30=2, 8-6=2, 24-24=0,
7837749248, 7844392960, 7852814336, 7866617856,
157099, 56402, 100697, 98371, -6643712,
12.171, 11.548, 11.424, 9.314,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage166-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage166/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage166-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage166-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage166-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage166-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage166.py`,
`logs/phase-tmpimage166-*.log`.
