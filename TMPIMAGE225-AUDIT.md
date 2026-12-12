# TMPIMAGE225 audit — `tmp/phase-*` census #225 (REPORT ONLY)
Lane TMPIMAGE225. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage225/` (census script, removed
at end, verified absent).
Logs: `logs/phase-tmpimage225-*.log`.
Harness: `scripts/test-tmpimage225.py`.
Sources read: `TMPIMAGE224-AUDIT.md` (28 dirs excl. own scan, 6 nonzero
  7657084 B depth≤2 / 1366804108 B du, 22 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 11.381h /
  drivers2 12.885h / pack10 11.385h remaining then at
  2026-12-12T09:03:45+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS215-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 31244 B at probe below, logs 9, scratch ABSENT).
Primary evidence: `logs/phase-tmpimage225-census.log` (probe
 2026-12-12T09:05:59+02:00, cutoff 2026-12-11T09:05:59+02:00;
 end listdir re-check in same log 2026-12-12T09:06:00+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status172 audit PRESENT 48164 logs 5 scratch ABSENT;
release191 audit PRESENT 30079 logs 5 scratch ABSENT;
hangsynth156 audit ABSENT logs 1 scratch PRESENT;
health206 audit PRESENT 20285 logs 20 scratch ABSENT;
assets215 audit PRESENT 31244 logs 9 scratch ABSENT;
pitgate36 audit PRESENT 9156 logs 1 scratch PRESENT;
push265 audit ABSENT logs 4 scratch PRESENT;
tmpimage225 audit ABSENT logs 1 scratch PRESENT;
tmpimage224 audit PRESENT 21027 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status172 phase-release191 phase-hangsynth156 phase-health206 phase-assets215 phase-pitgate36 phase-push265 phase-tmpimage225.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 3 of 7 briefed slots excl. own (phase-hangsynth156, phase-pitgate36, phase-push265 present; phase-status172, phase-release191, phase-health206, phase-assets215 no dir at snapshot).
Own `phase-tmpimage225` excluded from counts.
Churn TMPIMAGE224 probe (2026-12-12T09:03:45+02:00) -> this probe scan (2026-12-12T09:05:59+02:00):
`phase-assets214`, `phase-status172` dirs gone vs TMPIMAGE224 census;
`phase-hangsynth156`, `phase-pitgate36`, `phase-push265`, `phase-status173` dirs new at census snapshot scan vs TMPIMAGE224 census (next-generation/concurrent lanes);
guard trio + ipa + muperfect unchanged;
ASSETS215 audit PRESENT 31244 B at probe (logs 9, scratch ABSENT); snapshot-or-absent, may churn after probe — snapshot only.
Pre-scan volatile note: a listdir seconds before scan showed phase-assets215, phase-health206 dirs present; absent by scan, and phase-pitgate36, phase-status173 appeared by scan — churn volatile, census scan snapshot governs.
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T09:05:59+02:00 -> 2026-12-12T09:06:00+02:00: dir list 30 -> 30 excl. own (0, listdir only, no sizes; none added/removed);
post-census sibling recheck 2026-12-12T09:06:05+02:00 shows pitgate36/push265 scratch then ABSENT (logs 6/6) — volatile churn after probe, snapshot above governs.
Endprobe siblings at census endprobe: dir list identical 30; sibling audits status172 48164, release191 30079, health206 20285, assets215 31244, pitgate36 9156, tmpimage224 21027 unchanged sizes on post-census recheck, hangsynth156/push265/tmpimage225 audits still ABSENT.
Disk watch: census-live DF_FREE_LIVE 7474868224 at probe
(census log). TMPIMAGE224 probe token 7490752512.
Arithmetic: 7474868224-7490752512=-15884288
Arithmetic: 7679683-7657084=22599
Arithmetic: 1366826707-1366804108=22599
Arithmetic: 1367149538-1367126939=22599
Arithmetic: 30-28=2
Arithmetic: 6-6=0
Arithmetic: 24-22=2
Arithmetic: 57862+6681=64543
Arithmetic: 35799+6145=41944
Arithmetic: 64543-41944=22599
Arithmetic: 7657084-41944+57862+6681=7679683
Arithmetic: 11997+1668659+117808+57862+5816676+6681=7679683
Arithmetic: 430722241+929689528+117808+57862+6232587+6681=1366826707
Arithmetic: 1366826707+322831=1367149538
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE224 probe by -15884288 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7474868224 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7679683
- NONZERO_TOTAL_BYTES_DU 1366826707
- ALL_PHASE_DU_TOTAL 1367149538
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7474868224
- DF_FREE_END 7474864128

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-224 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2, `phase-pitgate36`, `phase-push265` briefed zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage225` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status172/release191/hangsynth156/health206/assets215/pitgate36/push265 + own — tmp/phase-status172 tmp/phase-release191 tmp/phase-hangsynth156 tmp/phase-health206 tmp/phase-assets215 tmp/phase-pitgate36 tmp/phase-push265 tmp/phase-tmpimage225 — 3 of 7 briefed present at snapshot scan: hangsynth156, pitgate36, push265);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-status173).

## Delta vs TMPIMAGE224

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE224:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE224 census scan: `phase-assets214`, `phase-status172`.
New at census snapshot scan: `phase-hangsynth156`, `phase-pitgate36`, `phase-push265`, `phase-status173`.
Phase dirs excl. own 28 -> 30 (+2; +4 new (hangsynth156, pitgate36, push265, status173) -2 gone (assets214, status172) = +2; scan snapshot 30, endprobe 30).
Depth≤2 nonzero total 7657084 -> 7679683 (+22599; new nonzero +64543 (hangsynth156 57862, status173 6681),
gone nonzero -41944 (assets214 35799, status172 6145),
gone zero -0 dirs,
new zero +2 dirs (pitgate36, push265),
guard/ipa/muperfect delta 0,
net +22599).
Arithmetic: 7679683-7657084=22599
Arithmetic: 1366826707-1366804108=22599
Arithmetic: 1367149538-1367126939=22599
Arithmetic: 30-28=2
Arithmetic: 6-6=0
Arithmetic: 24-22=2
Arithmetic: 57862+6681=64543
Arithmetic: 35799+6145=41944
Arithmetic: 64543-41944=22599
DU nonzero total 1366804108 -> 1366826707 (+22599). All-phase du
total 1367126939 -> 1367149538 (+22599). Zero count 22 -> 24
(depth≤2; gone zero none, gone nonzero assets214/status172, new zero pitgate36/push265, new nonzero hangsynth156/status173).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS215 audit PRESENT 31244 B at probe, scratch ABSENT at census snapshot; snapshot-or-absent recorded, sibling may churn after. TMPIMAGE224 audit PRESENT at probe (21027 B, logs 6, scratch ABSENT). Status172 audit PRESENT 48164, release191 PRESENT 30079, hangsynth156 ABSENT, health206 PRESENT 20285, pitgate36 PRESENT 9156, push265 ABSENT at probe. No endprobe-added dirs this lane (30 -> 30).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T09:05:59+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.831h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.900h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.201h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.448h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.137h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 12.848h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 11.344h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.107h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.106h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.105h) |
| tmp/phase-hangsynth156 | 57862 | 57862 | 1 | 2026-12-12T09:05:35+02:00 | 2026-12-12T09:05:58+02:00 | ACTIVE briefed nonzero depth≤2 (<24h, 0.000h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.105h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 13.387h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.099h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.100h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 10.099h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 11.348h remaining) |
| tmp/phase-pitgate36 | 0 | 0 | 0 | 2026-12-12T09:05:46+02:00 | 2026-12-12T09:05:46+02:00 | ZERO ACTIVE briefed (<24h, 0.004h) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.752h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.650h) |
| tmp/phase-push265 | 0 | 0 | 0 | 2026-12-12T09:04:02+02:00 | 2026-12-12T09:04:02+02:00 | ZERO ACTIVE briefed (<24h, 0.032h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.051h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.051h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.051h) |
| tmp/phase-status173 | 6681 | 6681 | 1 | 2026-12-12T09:05:39+02:00 | 2026-12-12T09:05:39+02:00 | ACTIVE-UNKNOWN (<24h, 0.006h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.050h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.263h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.650h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.751h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.060h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status172, tmp/phase-release191, tmp/phase-health206, tmp/phase-assets215 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-hangsynth156, tmp/phase-pitgate36, tmp/phase-push265.
Endprobe churn: 0 30 -> 30 excl. own (listdir only, none added/removed, no sizes); post-census sibling recheck volatile (pitgate36/push265 scratch ABSENT by 09:06:05).
ASSETS215 sibling audit PRESENT 31244 B at probe (logs 9, scratch ABSENT at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 3 of 7 briefed slots excl. own at snapshot scan; endprobe 30 excl. own).
Nonzero depth≤2 total 7679683 B; nonzero `du -sb` total
1366826707 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367149538 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (14.009h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (13.387h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(11.152h old); touch newest 2026-12-11T19:50:13+02:00 (13.263h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T09:05:59+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE224/TMPIMAGE223/TMPRECLAIM1, re-timed live
at probe 2026-12-12T09:05:59+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE224 tokens
(untouched vs TMPIMAGE224); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 11.344 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 12.848 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 11.348 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T09:05:59+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 11.344h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 12.848h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 11.348h remaining). Live depth≤2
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
status172/release191/hangsynth156/health206/assets215/pitgate36/push265/tmpimage225 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE224 hours 11.381/12.885/11.385 at its probe, TMPIMAGE223 hours 11.413/12.917/11.417 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage225.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7679683,
NONZERO_TOTAL_BYTES_DU 1366826707, ALL_PHASE_DU_TOTAL 1367149538,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 11.344/12.848/11.348,
prior 11.381/12.885/11.385,
prior2 11.413/12.917/11.417,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status172
tmp/phase-release191 tmp/phase-hangsynth156
tmp/phase-health206 tmp/phase-assets215
tmp/phase-pitgate36 tmp/phase-push265
tmp/phase-tmpimage225
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets214 tmp/phase-status173
tmp/stockxbl/xbl.elf,
delta arithmetic 7679683-7657084=22599,
1366826707-1366804108=22599, 1367149538-1367126939=22599,
30-28=2, 6-6=0, 24-22=2,
7474868224, 7490752512,
-15884288, 64543, 41944, 22599, 14.009, 13.387, 13.263, 11.152,
31244, 48164, 30079, 20285, 9156, 21027, 57862, 6681,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage225-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage225/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage225-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage225-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage225-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage225-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage225.py`,
`logs/phase-tmpimage225-*.log`.
