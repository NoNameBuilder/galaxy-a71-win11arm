# TMPIMAGE304 audit — `tmp/phase-*` census #304 (REPORT ONLY)
Lane TMPIMAGE304. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage304/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage304-*.log`.
Harness: `scripts/test-tmpimage304.py`.
Sources read: `TMPIMAGE303-AUDIT.md` (30 dirs excl. own scan, 7 nonzero
7681904 B depth≤2 / 1366828928 B du at that census; 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.381h /
drivers2 8.885h / pack10 7.385h remaining then at
2026-12-12T13:03:45+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6404911104,
DF_FREE_END 6404878336 at TMPIMAGE303),
`ASSETS288-AUDIT.md` sibling snapshot-or-absent: PRESENT 27274 at probe below (logs 6, scratch True).
Primary evidence: `logs/phase-tmpimage304-census.log` (probe
  2026-12-12T13:05:48+02:00, cutoff 2026-12-11T13:05:48+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status217 audit ABSENT logs 1 scratch True;
release265 audit PRESENT 30556 logs 5 scratch False;
hangsynth203 audit ABSENT logs 6 scratch False;
health276 audit PRESENT 19190 logs 20 scratch False;
assets288 audit PRESENT 27274 logs 6 scratch True;
photorec53 audit PRESENT 12095 logs 0 scratch False;
push315 audit ABSENT logs 3 scratch True;
tmpimage304 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status217 phase-release265 phase-hangsynth203 phase-health276 phase-assets288 phase-photorec53 phase-push315 phase-tmpimage304.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-assets288, phase-push315, phase-status217 present; phase-hangsynth203, phase-health276, phase-photorec53, phase-release265 no dir at snapshot).
Own `phase-tmpimage304` excluded from counts.
Churn TMPIMAGE303 probe (2026-12-12T13:03:45+02:00) -> this probe scan (2026-12-12T13:05:48+02:00):
`phase-assets287`, `phase-push314`, `phase-release264`, `phase-status216` dirs gone vs TMPIMAGE303 census scan;
`phase-assets288`, `phase-health277`, `phase-push315`, `phase-status217` dirs new at census snapshot scan vs TMPIMAGE303 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS288 audit PRESENT 27274 at probe (logs 6, scratch True); sibling snapshot recorded.
End churn in census log: none (30 -> 30 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 30 -> 30 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6341652480 at probe
 (census log). TMPIMAGE303 probe token 6404911104.
DF_FREE_END 6366597120 at census end.
Arithmetic: 7640483-7681904=-41421
Arithmetic: 1366787507-1366828928=-41421
Arithmetic: 1367110338-1367151759=-41421
Arithmetic: 30-30=0
Arithmetic: 5-7=-2
Arithmetic: 25-23=2
Arithmetic: 25343-34140-5897-26727=-41421
Arithmetic: 25343+11997+1668659+117808+5816676=7640483
Arithmetic: 25343+430722241+929689528+117808+6232587=1366787507
Arithmetic: 1366787507+322831=1367110338
Arithmetic: 7681904-41421=7640483
Arithmetic: 1366828928-41421=1366787507
Arithmetic: 1367151759-41421=1367110338
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 34140+5897+26727=66764
Arithmetic: 6341652480-6404911104=-63258624
Arithmetic: 6366597120-6341652480=24944640
Arithmetic: 6366597120-6404878336=-38281216
Arithmetic: 6341652480-6404878336=-63225856
Arithmetic: 7.381-7.347=0.034
Arithmetic: 8.885-8.851=0.034
Arithmetic: 7.385-7.351=0.034
Arithmetic: 7640483+41421=7681904
Live free vs TMPIMAGE303 probe by -63258624 B; DF volatile (+24944640 B live->end in census seconds, sibling activity, no
per-lane attribution), re-measure live before any build. Notable:
6341652480 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7640483
- NONZERO_TOTAL_BYTES_DU 1366787507
- ALL_PHASE_DU_TOTAL 1367110338
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6341652480
- DF_FREE_END 6366597120

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-303 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage304` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status217/release265/hangsynth203/health276/assets288/photorec53/push315 + own — tmp/phase-status217 tmp/phase-release265 tmp/phase-hangsynth203 tmp/phase-health276 tmp/phase-assets288 tmp/phase-photorec53 tmp/phase-push315 tmp/phase-tmpimage304 — 3 of 7 briefed present at snapshot scan: assets288, push315, status217);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, tmp/phase-health277 present live but not in briefed set).

Derived ACTIVE live at probe: status217 audit ABSENT logs 1 scratch True; release265 audit PRESENT 30556 logs 5 scratch False; hangsynth203 audit ABSENT logs 6 scratch False; health276 audit PRESENT 19190 logs 20 scratch False; assets288 audit PRESENT 27274 logs 6 scratch True; photorec53 audit PRESENT 12095 logs 0 scratch False; push315 audit ABSENT logs 3 scratch True; tmpimage304 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE303

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE303:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 2026-12-11T23:00:03+02:00. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets288` (25343 nonzero), `phase-health277` (0 zero, not briefed), `phase-push315` (0 zero), `phase-status217` (0 zero). Gone vs TMPIMAGE303 census scan: `phase-assets287` (34140 nonzero), `phase-push314` (26727 nonzero), `phase-release264` (0 zero), `phase-status216` (5897 nonzero). Changed among survivors: none nonzero (guard/ipa/muperfect exact, other survivors zero unchanged).
Phase dirs excl. own 30 -> 30 (0; +4 new -4 gone = 0; scan snapshot 30, census end 30).
Depth≤2 nonzero total 7681904 -> 7640483 (-41421; new nonzero dirs 25343, gone nonzero 66764, survivor gain 0, net nonzero 5 (7 -> 5), net zero 25 (23 -> 25), guard/ipa/muperfect delta 0).
DU nonzero total 1366828928 -> 1366787507 (-41421). All-phase du
total 1367151759 -> 1367110338 (-41421). Zero count 23 -> 25
(depth≤2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS288 audit PRESENT 27274 at probe (logs 6, scratch True at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE303 audit PRESENT (see prior census). status217 audit ABSENT logs 1 scratch True; release265 audit PRESENT 30556 logs 5 scratch False; hangsynth203 audit ABSENT logs 6 scratch False; health276 audit PRESENT 19190 logs 20 scratch False; assets288 audit PRESENT 27274 logs 6 scratch True; photorec53 audit PRESENT 12095 logs 0 scratch False; push315 audit ABSENT logs 3 scratch True; tmpimage304 audit ABSENT logs 1 scratch True.
Endprobe churn +0 (30 -> 30).
Briefed-ACTIVE absent dirs at scan: tmp/phase-release265, tmp/phase-hangsynth203, tmp/phase-health276, tmp/phase-photorec53 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets288, tmp/phase-push315, tmp/phase-status217.
Briefed set change vs TMPIMAGE303: status217 replaces status216, release265 replaces release263 (tmp/phase-release264 present at TMPIMAGE303, not briefed then, gone now), hangsynth203 replaces hangsynth202, health276 replaces health275 (tmp/phase-health277 present live, not briefed this lane), assets288 replaces assets287, photorec53 new slot replacing pitgate52, push315 replaces push314, tmpimage304 replaces tmpimage303.
Guard trio fd10/drivers2/pack10 remaining then 7.381/8.885/7.385 at TMPIMAGE303 probe -> now 7.347/8.851/7.351 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T13:05:48+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.828h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.896h) |
| tmp/phase-assets288 | 25343 | 25343 | 2 | 2026-12-12T13:05:47+02:00 | 2026-12-12T13:05:47+02:00 | ACTIVE briefed nonzero (<24h, 0.000h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.197h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.445h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.133h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 8.851h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.347h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.103h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.103h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.102h) |
| tmp/phase-health277 | 0 | 0 | 0 | 2026-12-12T13:05:23+02:00 | 2026-12-12T13:05:23+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.007h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.102h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 17.384h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.096h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.097h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 14.096h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.351h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.749h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.647h) |
| tmp/phase-push315 | 0 | 0 | 0 | 2026-12-12T13:05:11+02:00 | 2026-12-12T13:05:11+02:00 | ZERO (ACTIVE briefed <24h, 0.010h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.048h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.048h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.047h) |
| tmp/phase-status217 | 0 | 0 | 0 | 2026-12-12T13:05:19+02:00 | 2026-12-12T13:05:19+02:00 | ZERO (ACTIVE briefed <24h, 0.008h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.047h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 17.260h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.647h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.747h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.057h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release265, tmp/phase-hangsynth203, tmp/phase-health276, tmp/phase-photorec53 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets288, tmp/phase-push315, tmp/phase-status217.
Endprobe churn: scan 30 -> census end 30 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS288 sibling audit PRESENT 27274 at probe (logs 6, scratch True at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 30 excl. own).
Nonzero depth≤2 total 7640483 B; nonzero `du -sb` total
1366787507 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367110338 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (18.006h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (17.384h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(15.149h old); touch newest 2026-12-11T19:50:13+02:00 (17.260h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T13:05:48+02:00. All `du -sb` rc0, no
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
(0 B on either measure
). Nothing deleted this lane.

## Updated reclaim timing spec (no deletion — coordinator decides)

Carried from TMPIMAGE303/TMPIMAGE302/TMPRECLAIM1, re-timed live
at probe 2026-12-12T13:05:48+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE303 tokens
(untouched vs TMPIMAGE303); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.347 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 8.851 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.351 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T13:05:48+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.347h remaining),
2026-12-12T21:56:52+02:00 (drivers2, 8.851h remaining),
2026-12-12T20:26:51+02:00 (pack10, 7.351h remaining).
Live depth≤2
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
status217/release265/hangsynth203/health276/assets288/photorec53/push315/tmpimage304 unless superseded explicitly); G4 path ≠ tmp/stockxbl
and tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.
Token: reclaim-after-crossings+G1..G6

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(ipa 2026-12-12T19:42:46+02:00, touch 2026-12-12T19:50:13+02:00, then fd10 guard 2026-12-12T20:26:37+02:00,
pack10 guard 2026-12-12T20:26:51+02:00, checkfix 2026-12-12T20:39:06+02:00, winhostspec 2026-12-12T21:20:57+02:00, drivers2 guard 2026-12-12T21:56:52+02:00) —
re-census then. Prior TMPIMAGE303 hours 7.381/8.885/7.385 at its probe, TMPIMAGE302 hours 7.415/8.919/7.419 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage304.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7640483,
NONZERO_TOTAL_BYTES_DU 1366787507, ALL_PHASE_DU_TOTAL 1367110338,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.347/8.851/7.351,
prior 7.381/8.885/7.385,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status217
tmp/phase-release265 tmp/phase-hangsynth203
tmp/phase-health276 tmp/phase-assets288
tmp/phase-photorec53 tmp/phase-push315
tmp/phase-tmpimage304
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health277
tmp/phase-status217
tmp/stockxbl/xbl.elf,
delta arithmetic 7640483-7681904=-41421,
delta arithmetic 1366787507-1366828928=-41421,
delta arithmetic 1367110338-1367151759=-41421,
delta arithmetic 30-30=0,
delta arithmetic 25+5=30,
6341652480, 6404911104,
-63258624,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage304-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage304/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage304-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage304-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage304-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage304-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage304.py`,
`logs/phase-tmpimage304-*.log`.
