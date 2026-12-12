# TMPIMAGE268 audit — `tmp/phase-*` census #268 (REPORT ONLY)
Lane TMPIMAGE268. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage268/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage268-*.log`.
Harness: `scripts/test-tmpimage268.py`.
Sources read: `TMPIMAGE267-AUDIT.md` (30 dirs excl. own scan, 4 nonzero
  7615140 B depth≤2 / 1366762164 B du, 26 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 9.532h /
  drivers2 11.036h / pack10 9.536h remaining then at
  2026-12-12T10:54:42+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS255-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 18712 at probe below, logs 10, scratch False).
Primary evidence: `logs/phase-tmpimage268-census.log` (probe
  2026-12-12T10:56:14+02:00, cutoff 2026-12-11T10:56:14+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
  logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status197 audit ABSENT logs 2 scratch True;
release229 audit PRESENT 29352 logs 5 scratch False;
hangsynth181 audit ABSENT logs 5 scratch False;
shafix97 audit PRESENT 3264 logs 6 scratch False;
assets255 audit PRESENT 18712 logs 10 scratch False;
stocksess49 audit PRESENT 16093 logs 6 scratch False;
push294 audit ABSENT logs 2 scratch True;
tmpimage268 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-assets255 phase-hangsynth181 phase-push294 phase-release229 phase-shafix97 phase-status197 phase-stocksess49 phase-tmpimage268.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 2 of 7 briefed slots excl. own (phase-push294, phase-status197 present; phase-assets255, phase-hangsynth181, phase-release229, phase-shafix97, phase-stocksess49 no dir at snapshot).
Own `phase-tmpimage268` excluded from counts.
Churn TMPIMAGE267 probe (2026-12-12T10:54:42+02:00) -> this probe scan (2026-12-12T10:56:14+02:00):
`phase-status197` dir new at census snapshot scan vs TMPIMAGE267 census scan;
`phase-assets255`, `phase-hangsynth181`, `phase-status196` dirs gone vs TMPIMAGE267 census scan;
`phase-push294` 0 -> 871 B nonzero at scan (was 0 zero at TMPIMAGE267);
guard trio + ipa + muperfect unchanged;
ASSETS255 audit PRESENT 18712 at probe (logs 10, scratch False); sibling snapshot-or-absent recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 28 -> 28 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 7006502912 at probe
(census log). TMPIMAGE267 probe token 7014395904.
Arithmetic: 7616011-7615140=871
Arithmetic: 1366763035-1366762164=871
Arithmetic: 1367085866-1367084995=871
Arithmetic: 28-30=-2
Arithmetic: 5-4=1
Arithmetic: 23-26=-3
Arithmetic: 0+871=871
Arithmetic: 871-0=871
Arithmetic: 1668659+11997+5816676+117808+871=7616011
Arithmetic: 430722241+929689528+6232587+117808+871=1366763035
Arithmetic: 1366763035+322831=1367085866
Arithmetic: 7006502912-7014395904=-7892992
Arithmetic: 7006441472-7006502912=-61440
Arithmetic: 7006441472-7014395904=-7954432
Arithmetic: 7006502912-7014293504=-7790592
Arithmetic: 7006441472-7014293504=-7852032
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 1668659+11997+5816676+117808+871=7616011
Arithmetic: 1668659+11997+5816676+117808=7615140
Live free vs TMPIMAGE267 probe by -7892992 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7006502912 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7616011
- NONZERO_TOTAL_BYTES_DU 1366763035
- ALL_PHASE_DU_TOTAL 1367085866
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7006502912
- DF_FREE_END 7006441472

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-267 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage268` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status197/release229/hangsynth181/shafix97/assets255/stocksess49/push294 + own — tmp/phase-status197 tmp/phase-release229 tmp/phase-hangsynth181 tmp/phase-shafix97 tmp/phase-assets255 tmp/phase-stocksess49 tmp/phase-push294 tmp/phase-tmpimage268 — 2 of 7 briefed present at snapshot scan: push294, status197);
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

## Delta vs TMPIMAGE267

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE267:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-status197` (0 zero). Gone vs TMPIMAGE267 census scan: `phase-assets255` (0 zero), `phase-hangsynth181` (0 zero), `phase-status196` (0 zero). Changed: `phase-push294` 0 -> 871 nonzero.
Phase dirs excl. own 30 -> 28 (-2; +1 new (status197) -3 gone (assets255, hangsynth181, status196) = -2; scan snapshot 28, census end 28).
Depth≤2 nonzero total 7615140 -> 7616011 (871; status197 0 -> 0 (0),
push294 0 -> 871 (871),
gone assets255 -0, hangsynth181 -0, status196 -0,
new zero +1 dir (status197),
gone zero -3 dir, push294 zero->nonzero -1 zero +1 nonzero, net zero -3, net nonzero 1,
guard/ipa/muperfect delta 0,
net 871).
DU nonzero total 1366762164 -> 1366763035 (871). All-phase du
total 1367084995 -> 1367085866 (871). Zero count 26 -> 23
(depth≤2; new zero status197, gone zero assets255/hangsynth181/status196, push294 zero->nonzero).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS255 audit PRESENT 18712 at probe (logs 10, scratch False at census snapshot); snapshot-or-absent recorded, sibling may churn after. TMPIMAGE267 audit PRESENT (see prior census). Status197 audit ABSENT at probe (logs 2, scratch True); release229 PRESENT at probe (29352, logs 5, scratch False); hangsynth181 ABSENT at probe (logs 5, scratch False); shafix97 PRESENT at probe (3264, logs 6, scratch False), assets255 PRESENT at probe (18712, logs 10, scratch False); stocksess49 PRESENT at probe (16093, logs 6, scratch False); push294 ABSENT at probe (logs 2, scratch True). Endprobe churn 0 (28 -> 28).
Briefed-ACTIVE absent dirs at scan: tmp/phase-assets255, tmp/phase-hangsynth181, tmp/phase-release229, tmp/phase-shafix97, tmp/phase-stocksess49 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-push294, tmp/phase-status197.
Guard trio fd10/drivers2/pack10 remaining then 9.532/11.036/9.536 at TMPIMAGE267 probe -> now 9.506/11.011/9.510 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T10:56:14+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.669h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 3.737h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.038h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.286h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.974h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 11.011h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 9.506h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.944h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.944h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.943h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.943h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 15.224h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.937h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.938h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 11.936h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 9.510h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.590h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.488h) |
| tmp/phase-push294 | 871 | 871 | 5 | 2026-12-12T10:55:56+02:00 | 2026-12-12T10:55:56+02:00 | ACTIVE briefed (<24h, 0.005h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.888h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.888h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.888h) |
| tmp/phase-status197 | 0 | 0 | 0 | 2026-12-12T10:56:00+02:00 | 2026-12-12T10:56:00+02:00 | ZERO (ACTIVE briefed <24h, 0.004h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.887h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.100h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.488h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.588h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.898h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-assets255, tmp/phase-hangsynth181, tmp/phase-release229, tmp/phase-shafix97, tmp/phase-stocksess49 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-push294, tmp/phase-status197.
Endprobe churn: scan 28 -> census end 28 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS255 sibling audit PRESENT 18712 at probe (logs 10, scratch False at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
 2 of 7 briefed slots excl. own at snapshot scan; census end 28 excl. own).
Nonzero depth≤2 total 7616011 B; nonzero `du -sb` total
1366763035 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367085866 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (15.847h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (15.224h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(12.989h old); touch newest 2026-12-11T19:50:13+02:00 (15.100h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T10:56:14+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE267/TMPIMAGE266/TMPRECLAIM1, re-timed live
at probe 2026-12-12T10:56:14+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE267 tokens
(untouched vs TMPIMAGE267); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 9.506 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 11.011 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 9.510 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T10:56:14+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 9.506h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 11.011h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 9.510h remaining). Live depth≤2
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
status197/release229/hangsynth181/shafix97/assets255/stocksess49/push294/tmpimage268 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE267 hours 9.532/11.036/9.536 at its probe, TMPIMAGE266 hours 9.553/11.057/9.557 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage268.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7616011,
NONZERO_TOTAL_BYTES_DU 1366763035, ALL_PHASE_DU_TOTAL 1367085866,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 9.506/11.011/9.510,
prior 9.532/11.036/9.536,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status197
tmp/phase-release229 tmp/phase-hangsynth181
tmp/phase-shafix97 tmp/phase-assets255
tmp/phase-stocksess49 tmp/phase-push294
tmp/phase-tmpimage268
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7616011-7615140=871,
1366763035-1366762164=871, 1367085866-1367084995=871,
28-30=-2, 5-4=1, 23-26=-3,
7006502912, 7014395904,
-7892992, -61440, -7954432, -7790592, -7852032, 871,
29352, 3264, 18712, 16093, 15.847, 15.224, 15.100, 12.989,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage268-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage268/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage268-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage268-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage268-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage268-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage268.py`,
`logs/phase-tmpimage268-*.log`.
