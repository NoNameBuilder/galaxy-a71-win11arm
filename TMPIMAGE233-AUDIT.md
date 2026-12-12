# TMPIMAGE233 audit — `tmp/phase-*` census #233 (REPORT ONLY)
Lane TMPIMAGE233. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage233/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage233-*.log`.
Harness: `scripts/test-tmpimage233.py`.
Sources read: `TMPIMAGE232-AUDIT.md` (28 dirs excl. own scan, 4 nonzero
  7615140 B depth≤2 / 1366762164 B du, 24 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 10.732h /
  drivers2 12.236h / pack10 10.736h remaining then at
  2026-12-12T09:42:42+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS220-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 29987 B at probe below, logs 4, scratch PRESENT).
Primary evidence: `logs/phase-tmpimage233-census.log` (probe
 2026-12-12T09:44:36+02:00, cutoff 2026-12-11T09:44:36+02:00;
 end listdir re-check in same log, names/mtimes only, no sizes;
 second endprobe `logs/phase-tmpimage233-endprobe.log`
 2026-12-12T09:44:48+02:00).
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status177 audit PRESENT 50384 logs 2 scratch PRESENT;
release197 audit PRESENT 29105 logs 1 scratch PRESENT;
hangsynth160 audit ABSENT logs 2 scratch ABSENT;
health212 audit ABSENT logs 16 scratch PRESENT;
assets220 audit PRESENT 29987 logs 4 scratch PRESENT;
photorec38 audit PRESENT 13363 logs 6 scratch ABSENT;
push272 audit ABSENT logs 0 scratch PRESENT;
tmpimage233 audit ABSENT logs 1 scratch PRESENT;
tmpimage232 audit PRESENT 20639 logs 7 scratch ABSENT.
ACTIVE_NAMES phase-status177 phase-release197 phase-hangsynth160 phase-health212 phase-assets220 phase-photorec38 phase-push272 phase-tmpimage233.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 5 of 7 briefed slots excl. own (phase-status177, phase-release197, phase-health212, phase-assets220, phase-push272 present; phase-hangsynth160, phase-photorec38 no dir at snapshot).
Own `phase-tmpimage233` excluded from counts.
Churn TMPIMAGE232 probe (2026-12-12T09:42:42+02:00) -> this probe scan (2026-12-12T09:44:36+02:00):
`phase-hangsynth160`, `phase-push271` dirs gone vs TMPIMAGE232 census scan;
`phase-assets220`, `phase-health212`, `phase-push272`, `phase-release197`, `phase-status177` dirs new at census snapshot scan vs TMPIMAGE232 census scan (status177 was a census-end/endprobe addition there);
guard trio + ipa + muperfect unchanged;
ASSETS220 audit PRESENT 29987 at probe (logs 4, scratch PRESENT; was ABSENT at TMPIMAGE232 probe as ASSETS219); snapshot-or-absent, may churn after probe — snapshot only.
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T09:44:36+02:00 -> 2026-12-12T09:44:36+02:00: dir list 31 -> 31 excl. own (listdir only, no sizes; no change in census log);
second endprobe 2026-12-12T09:44:48+02:00 shows 30 excl. own (phase-assets220 gone vs scan, logs 4 -> 10, scratch ABSENT; volatile churn after probe, snapshot above governs).
Endprobe siblings at census endprobe: dir list 30; sibling audits status177 50384, release197 29105, hangsynth160 ABSENT, health212 ABSENT, assets220 29987, photorec38 13363, push272 ABSENT, tmpimage232 20639 on recheck.
Disk watch: census-live DF_FREE_LIVE 7402692608 at probe
(census log). TMPIMAGE232 probe token 7413473280.
Arithmetic: 7402692608-7413473280=-10780672
Arithmetic: 7402676224-7402692608=-16384
Arithmetic: 7401353216-7402676224=-1323008
Arithmetic: 7402692608-7421775872=-19083264
Arithmetic: 7650033-7615140=34893
Arithmetic: 1366797057-1366762164=34893
Arithmetic: 1367119888-1367084995=34893
Arithmetic: 31-28=3
Arithmetic: 6-4=2
Arithmetic: 25-24=1
Arithmetic: 34893-34893=0
Arithmetic: 11997+1668659+117808+5816676+29181+5712=7650033
Arithmetic: 430722241+929689528+117808+6232587+29181+5712=1366797057
Arithmetic: 1366797057+322831=1367119888
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 29181+5712=34893
Live free vs TMPIMAGE232 probe by -10780672 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7402692608 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7650033
- NONZERO_TOTAL_BYTES_DU 1366797057
- ALL_PHASE_DU_TOTAL 1367119888
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7402692608
- DF_FREE_END 7402676224

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-232 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage233` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status177/release197/hangsynth160/health212/assets220/photorec38/push272 + own — tmp/phase-status177 tmp/phase-release197 tmp/phase-hangsynth160 tmp/phase-health212 tmp/phase-assets220 tmp/phase-photorec38 tmp/phase-push272 tmp/phase-tmpimage233 — 5 of 7 briefed present at snapshot scan: status177, release197, health212, assets220, push272);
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

## Delta vs TMPIMAGE232

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE232:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE232 census scan: `phase-hangsynth160`, `phase-push271`.
New at census snapshot scan: `phase-assets220`, `phase-health212`, `phase-push272`, `phase-release197`, `phase-status177`.
Phase dirs excl. own 28 -> 31 (3; +5 new (assets220, health212, push272, release197, status177) -2 gone (hangsynth160, push271) = 3; scan snapshot 31, census end 31, second endprobe 30).
Depth≤2 nonzero total 7615140 -> 7650033 (+34893; new nonzero +34893 (assets220 29181, status177 5712),
gone nonzero 0 (hangsynth160 0, push271 0),
gone zero -2 dirs (hangsynth160, push271),
new zero +3 dirs (health212, push272, release197),
guard/ipa/muperfect delta 0,
net +34893).
Arithmetic: 7650033-7615140=34893
Arithmetic: 1366797057-1366762164=34893
Arithmetic: 1367119888-1367084995=34893
Arithmetic: 31-28=3
Arithmetic: 6-4=2
Arithmetic: 25-24=1
DU nonzero total 1366762164 -> 1366797057 (+34893). All-phase du
total 1367084995 -> 1367119888 (+34893). Zero count 24 -> 25
(depth≤2; gone zero hangsynth160/push271, new zero health212/push272/release197, new nonzero assets220/status177).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS220 audit PRESENT 29987 at probe, logs 4, scratch PRESENT at census snapshot; snapshot-or-absent recorded, sibling may churn after (endprobe logs 10, scratch ABSENT, dir gone). TMPIMAGE232 audit PRESENT at probe (20639 B, logs 7, scratch ABSENT). Status177 audit PRESENT 50384, release197 PRESENT 29105, photorec38 PRESENT 13363 at probe; hangsynth160 ABSENT, health212 ABSENT, push272 ABSENT at probe. No endprobe-added dirs in scan snapshot (31); census end 31, second endprobe 30.
Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth160, tmp/phase-photorec38 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status177, tmp/phase-release197, tmp/phase-health212, tmp/phase-assets220, tmp/phase-push272.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T09:44:36+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.475h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 2.543h) |
| tmp/phase-assets220 | 29181 | 29181 | 2 | 2026-12-12T09:44:25+02:00 | 2026-12-12T09:44:25+02:00 | ACTIVE briefed nonzero (<24h, 0.003h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.844h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.092h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.780h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 12.204h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 10.700h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.750h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.750h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.749h) |
| tmp/phase-health212 | 0 | 0 | 0 | 2026-12-12T09:44:10+02:00 | 2026-12-12T09:44:10+02:00 | ZERO (ACTIVE briefed <24h, 0.007h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.749h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 14.030h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.743h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.744h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 10.742h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 10.704h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.396h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.294h) |
| tmp/phase-push272 | 0 | 0 | 0 | 2026-12-12T09:43:55+02:00 | 2026-12-12T09:43:55+02:00 | ZERO (ACTIVE briefed <24h, 0.011h) |
| tmp/phase-release197 | 0 | 0 | 0 | 2026-12-12T09:43:58+02:00 | 2026-12-12T09:43:58+02:00 | ZERO (ACTIVE briefed <24h, 0.011h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.695h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.694h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.694h) |
| tmp/phase-status177 | 5712 | 5712 | 1 | 2026-12-12T09:42:52+02:00 | 2026-12-12T09:42:52+02:00 | ACTIVE briefed nonzero (<24h, 0.029h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.694h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.906h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.294h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.394h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.704h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth160, tmp/phase-photorec38 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status177, tmp/phase-release197, tmp/phase-health212, tmp/phase-assets220, tmp/phase-push272.
Endprobe churn: scan 31 -> census end 31 (no change), second endprobe 30 excl. own at 09:44:48 (assets220 gone vs scan, volatile).
ASSETS220 sibling audit PRESENT 29987 at probe (logs 4, scratch PRESENT at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
 5 of 7 briefed slots excl. own at snapshot scan; census end 31 excl. own, second endprobe 30).
Nonzero depth≤2 total 7650033 B; nonzero `du -sb` total
1366797057 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367119888 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (14.653h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (14.030h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(11.796h old); touch newest 2026-12-11T19:50:13+02:00 (13.906h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T09:44:36+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE232/TMPIMAGE231/TMPRECLAIM1, re-timed live
at probe 2026-12-12T09:44:36+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE232 tokens
(untouched vs TMPIMAGE232); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 10.700 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 12.204 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 10.704 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T09:44:36+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 10.700h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 12.204h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 10.704h remaining). Live depth≤2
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
status177/release197/hangsynth160/health212/assets220/photorec38/push272/tmpimage233 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE232 hours 10.732/12.236/10.736 at its probe, TMPIMAGE231 hours 10.784/12.288/10.788 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage233.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7650033,
NONZERO_TOTAL_BYTES_DU 1366797057, ALL_PHASE_DU_TOTAL 1367119888,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 10.700/12.204/10.704,
prior 10.732/12.236/10.736,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status177
tmp/phase-release197 tmp/phase-hangsynth160
tmp/phase-health212 tmp/phase-assets220
tmp/phase-photorec38 tmp/phase-push272
tmp/phase-tmpimage233
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets220
tmp/phase-status177
tmp/stockxbl/xbl.elf,
delta arithmetic 7650033-7615140=34893,
1366797057-1366762164=34893, 1367119888-1367084995=34893,
31-28=3, 6-4=2, 25-24=1,
7402692608, 7413473280,
-10780672, 34893, 20639, 14.653, 14.030, 13.906, 11.796,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage233-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage233/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage233-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage233-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage233-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage233-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage233.py`,
`logs/phase-tmpimage233-*.log`.
