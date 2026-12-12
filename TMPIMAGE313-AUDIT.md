# TMPIMAGE313 audit — `tmp/phase-*` census #313 (REPORT ONLY)
Lane TMPIMAGE313. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage313/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage313-*.log`.
Harness: `scripts/test-tmpimage313.py`.
Sources read: `TMPIMAGE312-AUDIT.md` (28 dirs excl. own scan, 5 nonzero
7620887 B depth≤2 / 1366767911 B du, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 6.849h /
drivers2 8.353h / pack10 6.853h remaining then at
2026-12-12T13:35:40+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B),
`ASSETS296-AUDIT.md` sibling snapshot-or-absent: ABSENT at pre-census check, PRESENT at probe below (28935 B, logs 4, scratch True).
Primary evidence: `logs/phase-tmpimage313-census.log` (probe
  2026-12-12T13:38:44+02:00, cutoff 2026-12-11T13:38:44+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status221 audit ABSENT logs 1 scratch False;
release275 audit PRESENT 30724 logs 5 scratch False;
hangsynth209 audit ABSENT logs 3 scratch True;
health283 audit ABSENT logs 18 scratch True;
assets296 audit PRESENT 28935 logs 4 scratch True;
pitgate54 audit PRESENT 10025 logs 6 scratch False;
push321 audit ABSENT logs 3 scratch True;
tmpimage313 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status221 phase-release275 phase-hangsynth209 phase-health283 phase-assets296 phase-pitgate54 phase-push321 phase-tmpimage313.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed slots excl. own (phase-assets296, phase-hangsynth209, phase-health283, phase-push321 present; phase-status221, phase-release275, phase-pitgate54 no dir at snapshot).
Own `phase-tmpimage313` excluded from counts.
Churn TMPIMAGE312 probe (2026-12-12T13:35:40+02:00) -> this probe scan (2026-12-12T13:38:44+02:00):
`phase-assets296` 25256, `phase-hangsynth209` 120331, `phase-health283` 41, `phase-push321` 0 new at census snapshot scan vs TMPIMAGE312 census scan;
`phase-shafix107` 0, `phase-status220` 5747 gone vs TMPIMAGE312 census scan;
no other survivor size changes (guard trio + ipa + muperfect unchanged);
ASSETS296 audit PRESENT at probe (28935 B, logs 4, scratch True); sibling snapshot recorded.
End churn in census log: none (30 -> 30 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 30 -> 30 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6414970880 at probe
 (census log). TMPIMAGE312 probe token 6437011456.
DF_FREE_END 6414991360 at census end.
Arithmetic: 7760768-7620887=139881
Arithmetic: 1366907792-1366767911=139881
Arithmetic: 1367230623-1367090742=139881
Arithmetic: 30-28=2
Arithmetic: 7-5=2
Arithmetic: 23-23=0
Arithmetic: 25256+120331+41=145628
Arithmetic: 145628-5747=139881
Arithmetic: 7620887+145628-5747=7760768
Arithmetic: 11997+1668659+117808+5816676+25256+120331+41=7760768
Arithmetic: 430722241+929689528+117808+6232587+25256+120331+41=1366907792
Arithmetic: 1366907792+322831=1367230623
Arithmetic: 23+7=30
Arithmetic: 117808+25256+120331+41=263436
Arithmetic: 7760768-7497332=263436
Arithmetic: 1366907792-1366644356=263436
Arithmetic: 1366644356+263436=1366907792
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 6414970880-6437011456=-22040576
Arithmetic: 6414991360-6414970880=20480
Arithmetic: 6414991360-6437011456=-22020096
Arithmetic: 6414991360-6437072896=-22081536
Arithmetic: 6.849-6.798=0.051
Arithmetic: 8.353-8.302=0.051
Arithmetic: 6.853-6.802=0.051
Arithmetic: 25256-0=25256
Arithmetic: 120331-0=120331
Arithmetic: 41-0=41
Arithmetic: 5747-0=5747
Live free vs TMPIMAGE312 probe by -22040576 B; DF volatile (20480 B live->end in census seconds, sibling activity, no
per-lane attribution), re-measure live before any build. Notable:
6414970880 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7760768
- NONZERO_TOTAL_BYTES_DU 1366907792
- ALL_PHASE_DU_TOTAL 1367230623
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6414970880
- DF_FREE_END 6414991360

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-312 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2, `phase-push321` briefed-active zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage313` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status221/release275/hangsynth209/health283/assets296/pitgate54/push321 + own — tmp/phase-status221 tmp/phase-release275 tmp/phase-hangsynth209 tmp/phase-health283 tmp/phase-assets296 tmp/phase-pitgate54 tmp/phase-push321 tmp/phase-tmpimage313 — 4 of 7 briefed present at snapshot scan: phase-assets296, phase-hangsynth209, phase-health283, phase-push321);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, present live but not in briefed set).

Derived ACTIVE live at probe: status221 audit ABSENT logs 1 scratch False; release275 audit PRESENT 30724 logs 5 scratch False; hangsynth209 audit ABSENT logs 3 scratch True; health283 audit ABSENT logs 18 scratch True; assets296 audit PRESENT 28935 logs 4 scratch True; pitgate54 audit PRESENT 10025 logs 6 scratch False; push321 audit ABSENT logs 3 scratch True; tmpimage313 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE312

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE312:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 2026-12-11T23:00:03+02:00. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets296` (25256 nonzero), `phase-hangsynth209` (120331 nonzero), `phase-health283` (41 nonzero), `phase-push321` (0 zero). Gone vs TMPIMAGE312 census scan: `phase-shafix107` (0 zero), `phase-status220` (5747 nonzero). No other survivor changes.
Phase dirs excl. own 28 -> 30 (+2; +4 new -2 gone = +2; scan snapshot 30, census end 30).
Depth≤2 nonzero total 7620887 -> 7760768 (+139881; new nonzero dirs 145628, survivor change 0, gone nonzero dirs 5747, net nonzero 7 (5 -> 7), net zero 23 (23 -> 23), guard/ipa/muperfect delta 0).
DU nonzero total 1366767911 -> 1366907792 (+139881). All-phase du
total 1367090742 -> 1367230623 (+139881). Zero count 23 -> 23
(depth≤2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS296 audit PRESENT at probe (28935 B, logs 4, scratch True at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE312 audit PRESENT (see prior census). status221 audit ABSENT logs 1 scratch False; release275 audit PRESENT 30724 logs 5 scratch False; hangsynth209 audit ABSENT logs 3 scratch True; health283 audit ABSENT logs 18 scratch True; assets296 audit PRESENT 28935 logs 4 scratch True; pitgate54 audit PRESENT 10025 logs 6 scratch False; push321 audit ABSENT logs 3 scratch True; tmpimage313 audit ABSENT logs 1 scratch True.
Endprobe churn 0 (30 -> 30).
Briefed-ACTIVE absent dirs at scan: tmp/phase-status221, tmp/phase-release275, tmp/phase-pitgate54 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets296, tmp/phase-hangsynth209, tmp/phase-health283, tmp/phase-push321.
Briefed set change vs TMPIMAGE312: status221 replaces status220, release275 replaces release274, hangsynth209 replaces hangsynth208, health283 replaces shafix107, assets296 replaces assets295, pitgate54 replaces stocksess58, push321 replaces push320, tmpimage313 replaces tmpimage312.
Guard trio fd10/drivers2/pack10 remaining then 6.849/8.353/6.853 at TMPIMAGE312 probe -> now 6.798/8.302/6.802 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T13:38:44+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.377h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.445h) |
| tmp/phase-assets296 | 25256 | 25256 | 2 | 2026-12-12T13:38:19+02:00 | 2026-12-12T13:38:19+02:00 | ACTIVE (briefed nonzero <24h, 0.007h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.747h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.994h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.683h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 8.302h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 6.798h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.652h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.652h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.651h) |
| tmp/phase-hangsynth209 | 120331 | 120331 | 3 | 2026-12-12T13:38:44+02:00 | 2026-12-12T13:38:44+02:00 | ACTIVE (briefed nonzero <24h, 0.000h) |
| tmp/phase-health283 | 41 | 41 | 1 | 2026-12-12T13:37:56+02:00 | 2026-12-12T13:37:56+02:00 | ACTIVE (briefed nonzero <24h, 0.014h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.651h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 17.933h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.645h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.646h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 14.645h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 6.802h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.298h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.196h) |
| tmp/phase-push321 | 0 | 0 | 0 | 2026-12-12T13:37:04+02:00 | 2026-12-12T13:37:04+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.028h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.597h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.597h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.596h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.596h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 17.809h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.196h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.296h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.606h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status221, tmp/phase-release275, tmp/phase-pitgate54 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets296, tmp/phase-hangsynth209, tmp/phase-health283, tmp/phase-push321.
Endprobe churn: scan 30 -> census end 30 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS296 sibling audit PRESENT at probe (28935 B, logs 4, scratch True at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
4 of 7 briefed slots excl. own at snapshot scan; census end 30 excl. own).
Nonzero depth≤2 total 7760768 B; nonzero `du -sb` total
1366907792 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367230623 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (18.555h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (17.933h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(15.698h old); touch newest 2026-12-11T19:50:13+02:00 (17.809h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T13:38:44+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE312/TMPIMAGE311/TMPRECLAIM1, re-timed live
at probe 2026-12-12T13:38:44+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE312 tokens
(untouched vs TMPIMAGE312); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 6.798 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 8.302 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 6.802 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T13:38:44+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 6.798h remaining),
2026-12-12T21:56:52+02:00 (drivers2, 8.302h remaining),
2026-12-12T20:26:51+02:00 (pack10, 6.802h remaining).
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
status221/release275/hangsynth209/health283/assets296/pitgate54/push321/tmpimage313 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE312 hours 6.849/8.353/6.853 at its probe, TMPIMAGE311 hours 6.925/8.430/6.929 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage313.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7760768,
NONZERO_TOTAL_BYTES_DU 1366907792, ALL_PHASE_DU_TOTAL 1367230623,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 6.798/8.302/6.802,
prior 6.849/8.353/6.853,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status221
tmp/phase-release275 tmp/phase-hangsynth209
tmp/phase-health283 tmp/phase-assets296
tmp/phase-pitgate54 tmp/phase-push321
tmp/phase-tmpimage313
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets296
tmp/stockxbl/xbl.elf,
delta arithmetic 7760768-7620887=139881,
delta arithmetic 1366907792-1366767911=139881,
delta arithmetic 1367230623-1367090742=139881,
delta arithmetic 30-28=2,
delta arithmetic 23+7=30,
6414970880, 6437011456,
-22040576,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage313-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage313/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage313-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage313-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage313-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage313-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage313.py`,
`logs/phase-tmpimage313-*.log`.
