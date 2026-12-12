# TMPIMAGE269 audit — `tmp/phase-*` census #269 (REPORT ONLY)
Lane TMPIMAGE269. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage269/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage269-*.log`.
Harness: `scripts/test-tmpimage269.py`.
Sources read: `TMPIMAGE268-AUDIT.md` (28 dirs excl. own scan, 5 nonzero
  7616011 B depth≤2 / 1366763035 B du, 23 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 9.506h /
  drivers2 11.011h / pack10 9.510h remaining then at
  2026-12-12T10:56:14+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B; DF_FREE_LIVE 7006502912), `ASSETS256-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 19660 at probe below, logs 6, scratch True).
Primary evidence: `logs/phase-tmpimage269-census.log` (probe
  2026-12-12T10:57:59+02:00, cutoff 2026-12-11T10:57:59+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
  logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status197 audit PRESENT 60298 logs 4 scratch False;
release230 audit PRESENT 29305 logs 5 scratch False;
hangsynth182 audit ABSENT logs 2 scratch False;
health246 audit PRESENT 16970 logs 19 scratch False;
assets256 audit PRESENT 19660 logs 6 scratch True;
devsess48 audit ABSENT logs 2 scratch True;
push295 audit ABSENT logs 1 scratch True;
tmpimage269 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-assets256 phase-devsess48 phase-hangsynth182 phase-health246 phase-push295 phase-release230 phase-status197 phase-tmpimage269.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 3 of 7 briefed slots excl. own (phase-assets256, phase-devsess48, phase-push295 present; phase-hangsynth182, phase-health246, phase-release230, phase-status197 no dir at snapshot).
Own `phase-tmpimage269` excluded from counts.
Churn TMPIMAGE268 probe (2026-12-12T10:56:14+02:00) -> this probe scan (2026-12-12T10:57:59+02:00):
`phase-assets256` dir new at census snapshot scan vs TMPIMAGE268 census scan;
`phase-devsess48`, `phase-push295` dirs new at census snapshot scan vs TMPIMAGE268 census scan;
`phase-push294`, `phase-status197` dirs gone vs TMPIMAGE268 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS256 audit PRESENT 19660 at probe (logs 6, scratch True); sibling snapshot-or-absent recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 29 -> 29 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6999175168 at probe
(census log). TMPIMAGE268 probe token 7006502912.
Arithmetic: 7617854-7616011=1843
Arithmetic: 1366764878-1366763035=1843
Arithmetic: 1367087709-1367085866=1843
Arithmetic: 29-28=1
Arithmetic: 5-5=0
Arithmetic: 24-23=1
Arithmetic: 0+1843=1843
Arithmetic: 2714-871=1843
Arithmetic: 1668659+11997+5816676+117808+2714=7617854
Arithmetic: 430722241+929689528+6232587+117808+2714=1366764878
Arithmetic: 1366764878+322831=1367087709
Arithmetic: 6999175168-7006502912=-7327744
Arithmetic: 6999162880-6999175168=-12288
Arithmetic: 6999162880-7006502912=-7340032
Arithmetic: 6999175168-7006441472=-7266304
Arithmetic: 6999162880-7006441472=-7278592
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 1668659+11997+5816676+117808+2714=7617854
Arithmetic: 1668659+11997+5816676+117808+871=7616011
Live free vs TMPIMAGE268 probe by -7327744 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6999175168 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7617854
- NONZERO_TOTAL_BYTES_DU 1366764878
- ALL_PHASE_DU_TOTAL 1367087709
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6999175168
- DF_FREE_END 6999162880

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-268 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage269` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status197/release230/hangsynth182/health246/assets256/devsess48/push295 + own — tmp/phase-status197 tmp/phase-release230 tmp/phase-hangsynth182 tmp/phase-health246 tmp/phase-assets256 tmp/phase-devsess48 tmp/phase-push295 tmp/phase-tmpimage269 — 3 of 7 briefed present at snapshot scan: assets256, devsess48, push295);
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

## Delta vs TMPIMAGE268

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE268:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets256` (2714 nonzero), `phase-devsess48` (0 zero), `phase-push295` (0 zero). Gone vs TMPIMAGE268 census scan: `phase-push294` (871 nonzero), `phase-status197` (0 zero). Changed guard/ipa/muperfect: none.
Phase dirs excl. own 28 -> 29 (+1; +3 new (assets256, devsess48, push295) -2 gone (push294, status197) = +1; scan snapshot 29, census end 29).
Depth≤2 nonzero total 7616011 -> 7617854 (1843; assets256 0 -> 2714 (2714),
push294 871 -> 0 gone (-871),
new zero devsess48/push295 +2 dir, gone zero status197 -1 dir, net zero 1,
guard/ipa/muperfect delta 0,
net 1843).
DU nonzero total 1366763035 -> 1366764878 (1843). All-phase du
total 1367085866 -> 1367087709 (1843). Zero count 23 -> 24
(depth≤2; new zero devsess48/push295, gone zero status197, gone nonzero push294 +1 zero net? see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS256 audit PRESENT 19660 at probe (logs 6, scratch True at census snapshot); snapshot-or-absent recorded, sibling may churn after. TMPIMAGE268 audit PRESENT (see prior census). Status197 audit PRESENT at probe (60298, logs 4, scratch False); release230 PRESENT at probe (29305, logs 5, scratch False); hangsynth182 ABSENT at probe (logs 2, scratch False); health246 PRESENT at probe (16970, logs 19, scratch False), assets256 PRESENT at probe (19660, logs 6, scratch True); devsess48 ABSENT at probe (logs 2, scratch True); push295 ABSENT at probe (logs 1, scratch True). Endprobe churn 0 (29 -> 29).
Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth182, tmp/phase-health246, tmp/phase-release230, tmp/phase-status197 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets256, tmp/phase-devsess48, tmp/phase-push295.
Guard trio fd10/drivers2/pack10 remaining then 9.506/11.011/9.510 at TMPIMAGE268 probe -> now 9.477/10.981/9.481 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T10:57:59+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.698h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 3.766h) |
| tmp/phase-assets256 | 2714 | 2714 | 1 | 2026-12-12T10:57:55+02:00 | 2026-12-12T10:57:55+02:00 | ACTIVE briefed (<24h, 0.001h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.067h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.315h) |
| tmp/phase-devsess48 | 0 | 0 | 0 | 2026-12-12T10:57:40+02:00 | 2026-12-12T10:57:40+02:00 | ZERO (ACTIVE briefed <24h, 0.005h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.003h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 10.981h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 9.477h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.973h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.973h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.972h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.972h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 15.253h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.966h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.967h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 11.965h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 9.481h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.619h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.517h) |
| tmp/phase-push295 | 0 | 0 | 0 | 2026-12-12T10:57:43+02:00 | 2026-12-12T10:57:43+02:00 | ZERO (ACTIVE briefed <24h, 0.004h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.918h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.917h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.917h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.917h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.129h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.517h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.617h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.927h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth182, tmp/phase-health246, tmp/phase-release230, tmp/phase-status197 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-assets256, tmp/phase-devsess48, tmp/phase-push295.
Endprobe churn: scan 29 -> census end 29 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS256 sibling audit PRESENT 19660 at probe (logs 6, scratch True at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 3 of 7 briefed slots excl. own at snapshot scan; census end 29 excl. own).
Nonzero depth≤2 total 7617854 B; nonzero `du -sb` total
1366764878 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367087709 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (15.876h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (15.253h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(13.019h old); touch newest 2026-12-11T19:50:13+02:00 (15.129h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T10:57:59+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE268/TMPIMAGE267/TMPRECLAIM1, re-timed live
at probe 2026-12-12T10:57:59+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE268 tokens
(untouched vs TMPIMAGE268); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 9.477 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 10.981 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 9.481 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T10:57:59+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 9.477h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 10.981h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 9.481h remaining). Live depth≤2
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
status197/release230/hangsynth182/health246/assets256/devsess48/push295/tmpimage269 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE268 hours 9.506/11.011/9.510 at its probe, TMPIMAGE267 hours 9.532/11.036/9.536 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage269.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7617854,
NONZERO_TOTAL_BYTES_DU 1366764878, ALL_PHASE_DU_TOTAL 1367087709,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 9.477/10.981/9.481,
prior 9.506/11.011/9.510,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status197
tmp/phase-release230 tmp/phase-hangsynth182
tmp/phase-health246 tmp/phase-assets256
tmp/phase-devsess48 tmp/phase-push295
tmp/phase-tmpimage269
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7617854-7616011=1843,
1366764878-1366763035=1843, 1367087709-1367085866=1843,
29-28=1, 5-5=0, 24-23=1,
6999175168, 7006502912,
-7327744, -12288, -7340032, -7266304, -7278592, 1843,
60298, 29305, 16970, 19660, 15.876, 15.253, 15.129, 13.019,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage269-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage269/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage269-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage269-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage269-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage269-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage269.py`,
`logs/phase-tmpimage269-*.log`.
