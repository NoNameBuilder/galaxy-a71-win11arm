# TMPIMAGE226 audit — `tmp/phase-*` census #226 (REPORT ONLY)
Lane TMPIMAGE226. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage226/` (census script, removed
at end, verified absent).
Logs: `logs/phase-tmpimage226-*.log`.
Harness: `scripts/test-tmpimage226.py`.
Sources read: `TMPIMAGE225-AUDIT.md` (30 dirs excl. own scan, 6 nonzero
  7679683 B depth≤2 / 1366826707 B du, 24 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 11.344h /
  drivers2 12.848h / pack10 11.348h remaining then at
  2026-12-12T09:05:59+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS216-AUDIT.md` sibling
  snapshot-or-absent (ABSENT at probe below, logs 0, scratch ABSENT).
Primary evidence: `logs/phase-tmpimage226-census.log` (probe
 2026-12-12T09:10:58+02:00, cutoff 2026-12-11T09:10:58+02:00;
 end listdir re-check in same log 2026-12-12T09:11:00+02:00,
 names/mtimes only, no sizes; second endprobe
 `logs/phase-tmpimage226-endprobe.log` 2026-12-12T09:11:07+02:00).
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status173 audit ABSENT logs 1 scratch PRESENT;
release192 audit PRESENT 29569 logs 5 scratch ABSENT;
hangsynth156 audit ABSENT logs 6 scratch ABSENT;
health207 audit PRESENT 20657 logs 20 scratch ABSENT;
assets216 audit ABSENT logs 0 scratch ABSENT;
devsess39 audit PRESENT 19589 logs 2 scratch PRESENT;
push266 audit ABSENT logs 1 scratch PRESENT;
tmpimage226 audit ABSENT logs 1 scratch PRESENT;
tmpimage225 audit PRESENT 21207 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status173 phase-release192 phase-hangsynth156 phase-health207 phase-assets216 phase-devsess39 phase-push266 phase-tmpimage226.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 3 of 7 briefed slots excl. own (phase-status173, phase-devsess39, phase-push266 present; phase-release192, phase-hangsynth156, phase-health207, phase-assets216 no dir at snapshot).
Own `phase-tmpimage226` excluded from counts.
Churn TMPIMAGE225 probe (2026-12-12T09:05:59+02:00) -> this probe scan (2026-12-12T09:10:58+02:00):
`phase-hangsynth156`, `phase-pitgate36`, `phase-push265` dirs gone vs TMPIMAGE225 census;
`phase-devsess39`, `phase-health208`, `phase-push266`, `phase-release193` dirs new at census snapshot scan vs TMPIMAGE225 census (next-generation/concurrent lanes);
guard trio + ipa + muperfect unchanged;
ASSETS216 audit ABSENT at probe (logs 0, scratch ABSENT); snapshot-or-absent, may churn after probe — snapshot only.
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T09:10:58+02:00 -> 2026-12-12T09:11:00+02:00: dir list 31 -> 31 excl. own (0, listdir only, no sizes; none added/removed);
second endprobe 2026-12-12T09:11:07+02:00 shows 30 excl. own (phase-devsess39 then ABSENT, logs 4) — volatile churn after probe, snapshot above governs.
Endprobe siblings at census endprobe: dir list identical 31; sibling audits status173 ABSENT, release192 29569, hangsynth156 ABSENT, health207 20657, assets216 ABSENT, devsess39 19589, push266 ABSENT, tmpimage225 21207 on recheck.
Disk watch: census-live DF_FREE_LIVE 7480999936 at probe
(census log). TMPIMAGE225 probe token 7474868224.
Arithmetic: 7480999936-7474868224=6131712
Arithmetic: 7481430016-7480999936=430080
Arithmetic: 7627834-7679683=-51849
Arithmetic: 1366774858-1366826707=-51849
Arithmetic: 1367097689-1367149538=-51849
Arithmetic: 31-30=1
Arithmetic: 7-6=1
Arithmetic: 24-24=0
Arithmetic: 4500+1513=6013
Arithmetic: 6013-57862=-51849
Arithmetic: 7679683-57862+4500+1513=7627834
Arithmetic: 11997+1668659+117808+4500+1513+5816676+6681=7627834
Arithmetic: 430722241+929689528+117808+4500+1513+6232587+6681=1366774858
Arithmetic: 1366774858+322831=1367097689
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE225 probe by 6131712 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7480999936 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7627834
- NONZERO_TOTAL_BYTES_DU 1366774858
- ALL_PHASE_DU_TOTAL 1367097689
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7480999936
- DF_FREE_END 7481430016

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-225 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2, `phase-health208`, `phase-release193` briefed-unknown zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage226` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status173/release192/hangsynth156/health207/assets216/devsess39/push266 + own — tmp/phase-status173 tmp/phase-release192 tmp/phase-hangsynth156 tmp/phase-health207 tmp/phase-assets216 tmp/phase-devsess39 tmp/phase-push266 tmp/phase-tmpimage226 — 3 of 7 briefed present at snapshot scan: status173, devsess39, push266);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-health208, phase-release193).

## Delta vs TMPIMAGE225

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE225:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE225 census scan: `phase-hangsynth156`, `phase-pitgate36`, `phase-push265`.
New at census snapshot scan: `phase-devsess39`, `phase-health208`, `phase-push266`, `phase-release193`.
Phase dirs excl. own 30 -> 31 (+1; +4 new (devsess39, health208, push266, release193) -3 gone (hangsynth156, pitgate36, push265) = +1; scan snapshot 31, endprobe 31, second endprobe 30).
Depth≤2 nonzero total 7679683 -> 7627834 (-51849; new nonzero +6013 (devsess39 4500, push266 1513),
gone nonzero -57862 (hangsynth156 57862),
gone zero -0 B dirs,
new zero +2 dirs (health208, release193),
guard/ipa/muperfect delta 0,
net -51849).
Arithmetic: 7627834-7679683=-51849
Arithmetic: 1366774858-1366826707=-51849
Arithmetic: 1367097689-1367149538=-51849
Arithmetic: 31-30=1
Arithmetic: 7-6=1
Arithmetic: 24-24=0
Arithmetic: 4500+1513=6013
Arithmetic: 6013-57862=-51849
DU nonzero total 1366826707 -> 1366774858 (-51849). All-phase du
total 1367149538 -> 1367097689 (-51849). Zero count 24 -> 24
(depth≤2; gone zero pitgate36/push265, gone nonzero hangsynth156, new zero health208/release193, new nonzero devsess39/push266).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS216 audit ABSENT at probe, logs 0, scratch ABSENT at census snapshot; snapshot-or-absent recorded, sibling may churn after. TMPIMAGE225 audit PRESENT at probe (21207 B, logs 6, scratch ABSENT). Status173 audit ABSENT, release192 PRESENT 29569, hangsynth156 ABSENT, health207 PRESENT 20657, devsess39 PRESENT 19589, push266 ABSENT at probe. No endprobe-added dirs in census log (31 -> 31); second endprobe 30.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T09:10:58+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.914h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.982h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.283h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.531h) |
| tmp/phase-devsess39 | 4500 | 4500 | 1 | 2026-12-12T09:09:51+02:00 | 2026-12-12T09:09:51+02:00 | ACTIVE briefed nonzero depth≤2 (<24h, 0.018h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.220h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 12.765h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 11.261h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.189h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.189h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.188h) |
| tmp/phase-health208 | 0 | 0 | 0 | 2026-12-12T09:10:13+02:00 | 2026-12-12T09:10:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.012h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.188h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 13.470h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.182h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.183h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 10.182h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 11.265h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.835h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.733h) |
| tmp/phase-push266 | 1513 | 1513 | 1 | 2026-12-12T09:10:05+02:00 | 2026-12-12T09:10:05+02:00 | ACTIVE briefed nonzero depth≤2 (<24h, 0.015h) |
| tmp/phase-release193 | 0 | 0 | 0 | 2026-12-12T09:10:06+02:00 | 2026-12-12T09:10:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.014h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.134h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.134h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.133h) |
| tmp/phase-status173 | 6681 | 6681 | 1 | 2026-12-12T09:05:39+02:00 | 2026-12-12T09:05:39+02:00 | ACTIVE briefed nonzero depth≤2 (<24h, 0.088h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.133h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.346h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.733h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.833h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.143h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release192, tmp/phase-hangsynth156, tmp/phase-health207, tmp/phase-assets216 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status173, tmp/phase-devsess39, tmp/phase-push266.
Endprobe churn: 0 31 -> 31 excl. own (listdir only, none added/removed, no sizes); second endprobe 30 excl. own at 09:11:07 (devsess39 gone).
ASSETS216 sibling audit ABSENT at probe (logs 0, scratch ABSENT at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 3 of 7 briefed slots excl. own at snapshot scan; endprobe 31 excl. own, second endprobe 30).
Nonzero depth≤2 total 7627834 B; nonzero `du -sb` total
1366774858 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367097689 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (14.092h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (13.470h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(11.235h old); touch newest 2026-12-11T19:50:13+02:00 (13.346h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T09:10:58+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE225/TMPIMAGE224/TMPRECLAIM1, re-timed live
at probe 2026-12-12T09:10:58+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE225 tokens
(untouched vs TMPIMAGE225); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 11.261 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 12.765 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 11.265 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T09:10:58+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 11.261h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 12.765h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 11.265h remaining). Live depth≤2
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
status173/release192/hangsynth156/health207/assets216/devsess39/push266/tmpimage226 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE225 hours 11.344/12.848/11.348 at its probe, TMPIMAGE224 hours 11.381/12.885/11.385 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage226.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7627834,
NONZERO_TOTAL_BYTES_DU 1366774858, ALL_PHASE_DU_TOTAL 1367097689,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 11.261/12.765/11.265,
prior 11.344/12.848/11.348,
prior2 11.381/12.885/11.385,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status173
tmp/phase-release192 tmp/phase-hangsynth156
tmp/phase-health207 tmp/phase-assets216
tmp/phase-devsess39 tmp/phase-push266
tmp/phase-tmpimage226
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health208 tmp/phase-release193
tmp/stockxbl/xbl.elf,
delta arithmetic 7627834-7679683=-51849,
1366774858-1366826707=-51849, 1367097689-1367149538=-51849,
31-30=1, 7-6=1, 24-24=0,
7480999936, 7474868224,
6131712, 6013, 57862, -51849, 14.092, 13.470, 13.346, 11.235,
29569, 20657, 19589, 21207, 4500, 1513, 6681,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage226-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage226/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage226-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage226-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage226-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage226-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage226.py`,
`logs/phase-tmpimage226-*.log`.
