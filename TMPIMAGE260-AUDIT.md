# TMPIMAGE260 audit — `tmp/phase-*` census #260 (REPORT ONLY)
Lane TMPIMAGE260. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage260/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage260-*.log`.
Harness: `scripts/test-tmpimage260.py`.
Sources read: `TMPIMAGE259-AUDIT.md` (28 dirs excl. own scan, 4 nonzero
  7615140 B depth≤2 / 1366762164 B du, 24 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 9.815h /
  drivers2 11.319h / pack10 9.819h remaining then at
  2026-12-12T10:37:42+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS248-AUDIT.md` sibling
  snapshot-or-absent (PRESENT at probe below, 43371 B, logs 10, scratch False).
Primary evidence: `logs/phase-tmpimage260-census.log` (probe
  2026-12-12T10:39:09+02:00, cutoff 2026-12-11T10:39:09+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
  logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status192 audit ABSENT logs 2 scratch True;
release222 audit PRESENT 29531 logs 0 scratch True;
hangsynth178 audit ABSENT logs 3 scratch True;
health239 audit PRESENT 14786 logs 19 scratch False;
assets248 audit PRESENT 43371 logs 10 scratch False;
devsess46 audit PRESENT 19827 logs 3 scratch False;
push290 audit ABSENT logs 1 scratch True;
tmpimage260 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status192 phase-release222 phase-hangsynth178 phase-health239 phase-assets248 phase-devsess46 phase-push290 phase-tmpimage260.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 4 of 7 briefed slots excl. own (phase-status192, phase-release222, phase-hangsynth178, phase-push290 present; phase-health239, phase-assets248, phase-devsess46 no dir at snapshot).
Own `phase-tmpimage260` excluded from counts.
Churn TMPIMAGE259 probe (2026-12-12T10:37:42+02:00) -> this probe scan (2026-12-12T10:39:09+02:00):
`phase-assets249`, `phase-release222`, `phase-status192` dirs new at census snapshot scan vs TMPIMAGE259 census scan;
no dir gone vs TMPIMAGE259 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS248 audit PRESENT at probe (43371 B, logs 10, scratch False); sibling snapshot-or-absent recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 31 -> 31 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6615363584 at probe
(census log). TMPIMAGE259 probe token 7241900032.
Arithmetic: 6615363584-7241900032=-626536448
Arithmetic: 6582374400-6615363584=-32989184
Arithmetic: 7655376-7615140=40236
Arithmetic: 1366802400-1366762164=40236
Arithmetic: 1367125231-1367084995=40236
Arithmetic: 31-28=3
Arithmetic: 7-4=3
Arithmetic: 24-24=0
Arithmetic: 2752+29554+7930=40236
Arithmetic: 40236-0=40236
Arithmetic: 1668659+11997+5816676+117808+2752+29554+7930=7655376
Arithmetic: 430722241+929689528+6232587+117808+2752+29554+7930=1366802400
Arithmetic: 1366802400+322831=1367125231
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE259 probe by -626536448 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6615363584 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7655376
- NONZERO_TOTAL_BYTES_DU 1366802400
- ALL_PHASE_DU_TOTAL 1367125231
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6615363584
- DF_FREE_END 6582374400

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-259 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2, and briefed-active zero dirs hangsynth178/push290).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage260` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status192/release222/hangsynth178/health239/assets248/devsess46/push290 + own — tmp/phase-status192 tmp/phase-release222 tmp/phase-hangsynth178 tmp/phase-health239 tmp/phase-assets248 tmp/phase-devsess46 tmp/phase-push290 tmp/phase-tmpimage260 — 4 of 7 briefed present at snapshot scan: status192, release222, hangsynth178, push290);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-assets249).

## Delta vs TMPIMAGE259

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE259:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets249` (2752 nonzero), `phase-release222` (29554 nonzero), `phase-status192` (7930 nonzero). Gone vs TMPIMAGE259 census scan: none.
Phase dirs excl. own 28 -> 31 (+3; +3 new (assets249, release222, status192) -0 gone = +3; scan snapshot 31, census end 31).
Depth≤2 nonzero total 7615140 -> 7655376 (+40236; new nonzero +40236 (assets249 2752 + release222 29554 + status192 7930),
gone nonzero -0,
new zero +0 dir,
gone zero -0 dir, new nonzero +3 nonzero (net zero 0, net nonzero +3),
guard/ipa/muperfect delta 0,
net +40236).
DU nonzero total 1366762164 -> 1366802400 (+40236). All-phase du
total 1367084995 -> 1367125231 (+40236). Zero count 24 -> 24
(depth≤2; new zero none, gone zero none, new nonzero assets249/release222/status192).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS248 audit PRESENT at probe (43371 B, logs 10, scratch False at census snapshot); snapshot-or-absent recorded, sibling may churn after. TMPIMAGE259 audit PRESENT (see prior census). Status192 audit ABSENT at probe (logs 2, scratch True); release222 PRESENT at probe (29531, logs 0, scratch True); hangsynth178 ABSENT at probe (logs 3, scratch True); health239 PRESENT at probe (14786, logs 19, scratch False), assets248 PRESENT at probe (43371, logs 10, scratch False); devsess46 PRESENT at probe (19827, logs 3, scratch False); push290 ABSENT at probe (logs 1, scratch True). Endprobe churn 0 (31 -> 31).
Briefed-ACTIVE absent dirs at scan: tmp/phase-health239, tmp/phase-assets248, tmp/phase-devsess46 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status192, tmp/phase-release222, tmp/phase-hangsynth178, tmp/phase-push290.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T10:39:09+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.384h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 3.452h) |
| tmp/phase-assets249 | 2752 | 2752 | 1 | 2026-12-12T10:39:04+02:00 | 2026-12-12T10:39:04+02:00 | ACTIVE-UNKNOWN (<24h, 0.001h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.753h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.001h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.690h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 11.295h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 9.791h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.659h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.659h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.658h) |
| tmp/phase-hangsynth178 | 0 | 0 | 0 | 2026-12-12T10:39:01+02:00 | 2026-12-12T10:39:01+02:00 | ZERO ACTIVE briefed (<24h, 0.002h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.658h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 14.940h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.652h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.653h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 11.652h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 9.795h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.305h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.203h) |
| tmp/phase-push290 | 0 | 0 | 0 | 2026-12-12T10:37:40+02:00 | 2026-12-12T10:37:40+02:00 | ZERO ACTIVE briefed (<24h, 0.025h) |
| tmp/phase-release222 | 29554 | 29554 | 1 | 2026-12-12T10:38:49+02:00 | 2026-12-12T10:38:49+02:00 | ACTIVE briefed (<24h, 0.006h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.604h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.604h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.603h) |
| tmp/phase-status192 | 7930 | 7930 | 2 | 2026-12-12T10:38:07+02:00 | 2026-12-12T10:38:07+02:00 | ACTIVE briefed (<24h, 0.017h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.603h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.816h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.203h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.303h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.613h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-health239, tmp/phase-assets248, tmp/phase-devsess46 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status192, tmp/phase-release222, tmp/phase-hangsynth178, tmp/phase-push290.
Endprobe churn: scan 31 -> census end 31 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS248 sibling audit PRESENT at probe (43371 B, logs 10, scratch False at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 4 of 7 briefed slots excl. own at snapshot scan; census end 31 excl. own).
Nonzero depth≤2 total 7655376 B; nonzero `du -sb` total
1366802400 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367125231 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (15.562h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (14.940h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(12.705h old); touch newest 2026-12-11T19:50:13+02:00 (14.816h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T10:39:09+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE259/TMPIMAGE258/TMPRECLAIM1, re-timed live
at probe 2026-12-12T10:39:09+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE259 tokens
(untouched vs TMPIMAGE259); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 9.791 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 11.295 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 9.795 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T10:39:09+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 9.791h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 11.295h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 9.795h remaining). Live depth≤2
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
status192/release222/hangsynth178/health239/assets248/devsess46/push290/tmpimage260 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE259 hours 9.815/11.319/9.819 at its probe, TMPIMAGE258 hours 9.835/11.339/9.839 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage260.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7655376,
NONZERO_TOTAL_BYTES_DU 1366802400, ALL_PHASE_DU_TOTAL 1367125231,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 9.791/11.295/9.795,
prior 9.815/11.319/9.819,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status192
tmp/phase-release222 tmp/phase-hangsynth178
tmp/phase-health239 tmp/phase-assets248
tmp/phase-devsess46 tmp/phase-push290
tmp/phase-tmpimage260
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7655376-7615140=40236,
1366802400-1366762164=40236, 1367125231-1367084995=40236,
31-28=3, 7-4=3, 24-24=0,
6615363584, 7241900032,
-626536448, -32989184, 40236,
2752, 29554, 7930, 29531, 14786, 43371, 19827, 15.562, 14.940, 14.816, 12.705,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage260-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage260/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage260-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage260-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage260-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage260-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage260.py`,
`logs/phase-tmpimage260-*.log`.
