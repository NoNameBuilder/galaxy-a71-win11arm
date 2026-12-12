# TMPIMAGE256 audit — `tmp/phase-*` census #256 (REPORT ONLY)
Lane TMPIMAGE256. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage256/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage256-*.log`.
Harness: `scripts/test-tmpimage256.py`.
Sources read: `TMPIMAGE255-AUDIT.md` (31 dirs excl. own scan, 8 nonzero
  7709868 B depth≤2 / 1366856892 B du, 23 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 9.941h /
  drivers2 11.445h / pack10 9.945h remaining then at
  2026-12-12T10:30:09+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS244-AUDIT.md` sibling
  snapshot-or-absent (PRESENT at probe below, 39689 B, logs 10, scratch False).
Primary evidence: `logs/phase-tmpimage256-census.log` (probe
  2026-12-12T10:32:08+02:00, cutoff 2026-12-11T10:32:08+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
  logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status190 audit ABSENT logs 2 scratch True;
release217 audit PRESENT 29829 logs 6 scratch False;
hangsynth176 audit ABSENT logs 0 scratch True;
health235 audit PRESENT 14180 logs 19 scratch False;
assets244 audit PRESENT 39689 logs 10 scratch False;
photorec43 audit ABSENT logs 1 scratch True;
push288 audit ABSENT logs 1 scratch True;
tmpimage256 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status190 phase-release217 phase-hangsynth176 phase-health235 phase-assets244 phase-photorec43 phase-push288 phase-tmpimage256.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 4 of 7 briefed slots excl. own (phase-hangsynth176, phase-photorec43, phase-push288, phase-status190 present; phase-assets244, phase-health235, phase-release217 no dir at snapshot).
Own `phase-tmpimage256` excluded from counts.
Churn TMPIMAGE255 probe (2026-12-12T10:30:09+02:00) -> this probe scan (2026-12-12T10:32:08+02:00):
`phase-devsess45`, `phase-hangsynth175`, `phase-health234`, `phase-push287`, `phase-release217` dirs gone vs TMPIMAGE255 census scan;
`phase-hangsynth176`, `phase-photorec43`, `phase-push288`, `phase-status190` dirs new at census snapshot scan vs TMPIMAGE255 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS244 audit PRESENT at probe (39689 B, logs 10, scratch False).
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 30 -> 30 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 7262777344 at probe
(census log). TMPIMAGE255 probe token 7265751040.
Arithmetic: 7262777344-7265751040=-2973696
Arithmetic: 7262367744-7265091584=-2723840
Arithmetic: 7262777344-7265091584=-2314240
Arithmetic: 7262367744-7265751040=-3383296
Arithmetic: 7262777344-7262367744=409600
Arithmetic: 7617916-7709868=-91952
Arithmetic: 1366764940-1366856892=-91952
Arithmetic: 1367087771-1367179723=-91952
Arithmetic: 30-31=-1
Arithmetic: 5-8=-3
Arithmetic: 25-23=2
Arithmetic: 59561+30747+667+3753=94728
Arithmetic: 59561+30747+667+3753-2776=91952
Arithmetic: 2776-94728=-91952
Arithmetic: 11997+1668659+117808+5816676+2776=7617916
Arithmetic: 430722241+929689528+117808+6232587+2776=1366764940
Arithmetic: 1366764940+322831=1367087771
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE255 probe by -2973696 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7262777344 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7617916
- NONZERO_TOTAL_BYTES_DU 1366764940
- ALL_PHASE_DU_TOTAL 1367087771
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7262777344
- DF_FREE_END 7262367744

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-255 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2, and briefed-active zero dirs hangsynth176/push288/status190).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage256` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status190/release217/hangsynth176/health235/assets244/photorec43/push288 + own — tmp/phase-status190 tmp/phase-release217 tmp/phase-hangsynth176 tmp/phase-health235 tmp/phase-assets244 tmp/phase-photorec43 tmp/phase-push288 tmp/phase-tmpimage256 — 4 of 7 briefed present at snapshot scan: hangsynth176, photorec43, push288, status190);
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

## Delta vs TMPIMAGE255

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE255:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE255 census scan: `phase-devsess45` (0 zero), `phase-hangsynth175` (59561 nonzero), `phase-health234` (30747 nonzero), `phase-push287` (667 nonzero), `phase-release217` (3753 nonzero). New at census snapshot scan: `phase-hangsynth176` (0 zero), `phase-photorec43` (2776 nonzero), `phase-push288` (0 zero), `phase-status190` (0 zero).
Phase dirs excl. own 31 -> 30 (-1; +4 new (hangsynth176, photorec43, push288, status190) -5 gone (devsess45, hangsynth175, health234, push287, release217) = -1; scan snapshot 30, census end 30).
Depth≤2 nonzero total 7709868 -> 7617916 (-91952; new nonzero +2776 (photorec43 2776),
gone nonzero -94728 (hangsynth175 59561 + health234 30747 + push287 667 + release217 3753),
new zero +3 dirs (hangsynth176, push288, status190),
gone zero -1 dir (devsess45), photorec43 new nonzero +1 nonzero (net zero +2, net nonzero -3),
guard/ipa/muperfect delta 0,
net -91952).
DU nonzero total 1366856892 -> 1366764940 (-91952). All-phase du
total 1367179723 -> 1367087771 (-91952). Zero count 23 -> 25
(depth≤2; new zero hangsynth176/push288/status190, new nonzero photorec43, gone nonzero hangsynth175/health234/push287/release217, gone zero devsess45).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS244 audit PRESENT at probe (39689 B, logs 10, scratch False at census snapshot); snapshot-or-absent recorded, sibling may churn after. TMPIMAGE255 audit PRESENT (see prior census). Status190 audit ABSENT at probe (logs 2, scratch True); release217 PRESENT at probe (29829, logs 6, scratch False); hangsynth176 ABSENT at probe (logs 0, scratch True); health235 PRESENT at probe (14180, logs 19, scratch False), assets244 PRESENT at probe; photorec43 ABSENT at probe (logs 1, scratch True); push288 ABSENT at probe (logs 1, scratch True). Endprobe churn 0 (30 -> 30).
Briefed-ACTIVE absent dirs at scan: tmp/phase-assets244, tmp/phase-health235, tmp/phase-release217 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-hangsynth176, tmp/phase-photorec43, tmp/phase-push288, tmp/phase-status190.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T10:32:08+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.267h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 3.335h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.636h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.884h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.572h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 11.412h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 9.908h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.542h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.542h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.541h) |
| tmp/phase-hangsynth176 | 0 | 0 | 0 | 2026-12-12T10:30:48+02:00 | 2026-12-12T10:30:48+02:00 | ZERO ACTIVE briefed (<24h, 0.022h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.541h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 14.823h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.535h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.536h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 11.535h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 9.912h remaining) |
| tmp/phase-photorec43 | 2776 | 2776 | 1 | 2026-12-12T10:31:58+02:00 | 2026-12-12T10:31:58+02:00 | ACTIVE briefed nonzero (<24h, 0.003h) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.188h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.086h) |
| tmp/phase-push288 | 0 | 0 | 0 | 2026-12-12T10:31:41+02:00 | 2026-12-12T10:31:41+02:00 | ZERO ACTIVE briefed (<24h, 0.007h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.487h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.487h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.486h) |
| tmp/phase-status190 | 0 | 0 | 0 | 2026-12-12T10:30:53+02:00 | 2026-12-12T10:30:53+02:00 | ZERO ACTIVE briefed (<24h, 0.021h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.486h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.699h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.086h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.186h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.496h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-assets244, tmp/phase-health235, tmp/phase-release217 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-hangsynth176, tmp/phase-photorec43, tmp/phase-push288, tmp/phase-status190.
Endprobe churn: scan 30 -> census end 30 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS244 sibling audit PRESENT at probe (39689 B, logs 10, scratch False at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
 4 of 7 briefed slots excl. own at snapshot scan; census end 30 excl. own).
Nonzero depth≤2 total 7617916 B; nonzero `du -sb` total
1366764940 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367087771 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (15.445h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (14.823h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(12.588h old); touch newest 2026-12-11T19:50:13+02:00 (14.699h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T10:32:08+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE255/TMPIMAGE254/TMPRECLAIM1, re-timed live
at probe 2026-12-12T10:32:08+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE255 tokens
(untouched vs TMPIMAGE255); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 9.908 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 11.412 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 9.912 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T10:32:08+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 9.908h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 11.412h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 9.912h remaining). Live depth≤2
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
status190/release217/hangsynth176/health235/assets244/photorec43/push288/tmpimage256 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE255 hours 9.941/11.445/9.945 at its probe, TMPIMAGE254 hours 9.971/11.475/9.974 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage256.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7617916,
NONZERO_TOTAL_BYTES_DU 1366764940, ALL_PHASE_DU_TOTAL 1367087771,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 9.908/11.412/9.912,
prior 9.941/11.445/9.945,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status190
tmp/phase-release217 tmp/phase-hangsynth176
tmp/phase-health235 tmp/phase-assets244
tmp/phase-photorec43 tmp/phase-push288
tmp/phase-tmpimage256
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7617916-7709868=-91952,
1366764940-1366856892=-91952, 1367087771-1367179723=-91952,
30-31=-1, 5-8=-3, 25-23=2,
7262777344, 7265751040, 7262367744, 7265091584,
-2973696, -2723840, -2314240, -3383296, 409600, -91952, 94728, 59561, 30747, 667, 3753, 2776, 29829, 14180, 39689, 15.445, 14.823, 14.699, 12.588,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage256-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage256/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage256-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage256-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage256-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage256-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage256.py`,
`logs/phase-tmpimage256-*.log`.
