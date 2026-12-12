# TMPIMAGE278 audit — `tmp/phase-*` census #278 (REPORT ONLY)
Lane TMPIMAGE278. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage278/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage278-*.log`.
Harness: `scripts/test-tmpimage278.py`.
Sources read: `TMPIMAGE277-AUDIT.md` (31 dirs excl. own scan, 7 nonzero
7629528 predecessor token 7629528 B depth≤2 / 1366776552 B du,
24 zero, stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 8.232h /
drivers2 9.736h / pack10 8.236h remaining then at
2026-12-12T12:12:43+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6476521472 at TMPIMAGE277), `ASSETS264-AUDIT.md` sibling
snapshot-or-absent (PRESENT 23447 at probe below, logs 10, scratch False).
Primary evidence: `logs/phase-tmpimage278-census.log` (probe
2026-12-12T12:14:42+02:00, cutoff 2026-12-11T12:14:42+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status202 audit ABSENT logs 3 scratch True;
release239 audit PRESENT 30175 logs 5 scratch False;
hangsynth187 audit ABSENT logs 6 scratch False;
health255 audit PRESENT 15427 logs 18 scratch False;
assets264 audit PRESENT 23447 logs 10 scratch False;
stocksess51 audit PRESENT 16710 logs 6 scratch False;
push300 audit PRESENT 4710 logs 9 scratch False;
tmpimage278 audit ABSENT logs 1 scratch True (own census log at probe).
ACTIVE_NAMES phase-status202 phase-release239 phase-hangsynth187 phase-health255 phase-assets264 phase-stocksess51 phase-push300 phase-tmpimage278.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
1 of 7 briefed slots excl. own (phase-status202 present; phase-release239, phase-hangsynth187, phase-health255, phase-assets264, phase-stocksess51, phase-push300 no dir at snapshot).
Own `phase-tmpimage278` excluded from counts.
Churn TMPIMAGE277 probe (2026-12-12T12:12:43+02:00) -> this probe scan (2026-12-12T12:14:42+02:00):
`phase-hangsynth188`, `phase-pitgate47`, `phase-status202` dirs new at census snapshot scan vs TMPIMAGE277 census scan;
`phase-assets263`, `phase-hangsynth187`, `phase-health254`, `phase-push300`, `phase-status201` dirs gone vs TMPIMAGE277 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS264 audit PRESENT 23447 at probe (logs 10, scratch False); sibling snapshot recorded (PRESENT at probe).
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 29 -> 29 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6793539584 at probe
(census log). TMPIMAGE277 probe token 6476521472.
DF_FREE_END 6793519104 at census end (churn during census).
Arithmetic: 7671742-7629528=42214
Arithmetic: 1366818766-1366776552=42214
Arithmetic: 1367141597-1367099383=42214
Arithmetic: 29-31=-2
Arithmetic: 7-7=0
Arithmetic: 22-24=-2
Arithmetic: 49811+40+6751-3169-1601-9618=42214
Arithmetic: 1668659+11997+5816676+117808+6751+49811+40=7671742
Arithmetic: 929689528+430722241+6232587+117808+6751+49811+40=1366818766
Arithmetic: 1366818766+322831=1367141597
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+6751=1366768915
Arithmetic: 1366768915+49811=1366818726
Arithmetic: 1366818726+40=1366818766
Arithmetic: 6793539584-6476521472=317018112
Arithmetic: 6793519104-6793539584=-20480
Arithmetic: 6793539584-6443270144=350269440
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 8.232-8.199=0.033
Arithmetic: 9.736-9.703=0.033
Arithmetic: 8.236-8.202=0.034
Live free vs TMPIMAGE277 probe by 317018112 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6793539584 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7671742
- NONZERO_TOTAL_BYTES_DU 1366818766
- ALL_PHASE_DU_TOTAL 1367141597
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6793539584
- DF_FREE_END 6793519104

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-277 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage278` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status202/release239/hangsynth187/health255/assets264/stocksess51/push300 + own — tmp/phase-status202 tmp/phase-release239 tmp/phase-hangsynth187 tmp/phase-health255 tmp/phase-assets264 tmp/phase-stocksess51 tmp/phase-push300 tmp/phase-tmpimage278 — 1 of 7 briefed present at snapshot scan: status202);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-hangsynth188, phase-pitgate47).

## Delta vs TMPIMAGE277

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE277:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-hangsynth188` (49811 nonzero, ACTIVE-UNKNOWN), `phase-pitgate47` (40 nonzero, ACTIVE-UNKNOWN), `phase-status202` (6751 nonzero, ACTIVE briefed). Gone vs TMPIMAGE277 census scan: `phase-assets263` (3169 nonzero), `phase-hangsynth187` (0 zero), `phase-health254` (0 zero), `phase-push300` (1601 nonzero), `phase-status201` (9618 nonzero). Changed guard/ipa/muperfect: none.
Phase dirs excl. own 31 -> 29 (-2; +3 new (hangsynth188, pitgate47, status202) -5 gone (assets263, hangsynth187, health254, push300, status201) = -2; scan snapshot 29, census end 29).
Depth≤2 nonzero total 7629528 -> 7671742 (+42214; hangsynth188 0 -> 49811 new, pitgate47 0 -> 40 new, status202 0 -> 6751 new, assets263 3169 -> 0 gone, push300 1601 -> 0 gone, status201 9618 -> 0 gone, hangsynth187/health254 zero no size effect, new nonzero +3 dir, gone nonzero -3 dir, net nonzero 0 (7 -> 7), net zero -2 (24 -> 22), guard/ipa/muperfect delta 0, net +42214).
DU nonzero total 1366776552 -> 1366818766 (+42214). All-phase du
total 1367099383 -> 1367141597 (+42214). Zero count 24 -> 22
(depth≤2; gone nonzero assets263/push300/status201 -3 zero effect, gone zero hangsynth187/health254 -2 zero, new nonzero hangsynth188/pitgate47/status202 no zero effect, net -2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS264 audit PRESENT 23447 at probe (logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE277 audit PRESENT (see prior census). Status202 audit ABSENT at probe (logs 3, scratch True); release239 PRESENT at probe (30175, logs 5, scratch False); hangsynth187 ABSENT at probe (logs 6, scratch False); health255 PRESENT at probe (15427, logs 18, scratch False); assets264 PRESENT at probe (23447, logs 10, scratch False); stocksess51 PRESENT at probe (16710, logs 6, scratch False); push300 PRESENT at probe (4710, logs 9, scratch False). Endprobe churn 0 (29 -> 29).
Briefed-ACTIVE absent dirs at scan: tmp/phase-release239, tmp/phase-hangsynth187, tmp/phase-health255, tmp/phase-assets264, tmp/phase-stocksess51, tmp/phase-push300 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status202.
Guard trio fd10/drivers2/pack10 remaining then 8.232/9.736/8.236 at TMPIMAGE277 probe -> now 8.199/9.703/8.202 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:14:42+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.976h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.045h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.346h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.593h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.282h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.703h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 8.199h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.252h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.251h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.250h) |
| tmp/phase-hangsynth188 | 49811 | 49811 | 1 | 2026-12-12T12:14:39+02:00 | 2026-12-12T12:14:39+02:00 | ACTIVE-UNKNOWN (<24h, 0.001h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.250h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 16.532h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.245h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.246h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.244h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 8.202h remaining) |
| tmp/phase-pitgate47 | 40 | 40 | 2 | 2026-12-12T12:14:42+02:00 | 2026-12-12T12:14:42+02:00 | ACTIVE-UNKNOWN (<24h, 0.000h) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.897h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.795h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.196h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.196h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.196h) |
| tmp/phase-status202 | 6751 | 6751 | 1 | 2026-12-12T12:13:43+02:00 | 2026-12-12T12:13:43+02:00 | ACTIVE briefed (<24h, 0.016h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.195h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.408h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.796h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.896h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.205h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release239, tmp/phase-hangsynth187, tmp/phase-health255, tmp/phase-assets264, tmp/phase-stocksess51, tmp/phase-push300 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status202.
Endprobe churn: scan 29 -> census end 29 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS264 sibling audit PRESENT 23447 at probe (logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
1 of 7 briefed slots excl. own at snapshot scan; census end 29 excl. own).
Nonzero depth≤2 total 7671742 B; nonzero `du -sb` total
1366818766 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367141597 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.154h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (16.532h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.297h old); touch newest 2026-12-11T19:50:13+02:00 (16.408h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:14:42+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE277/TMPIMAGE276/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:14:42+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE277 tokens
(untouched vs TMPIMAGE277); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 8.199 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.703 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 8.202 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:14:42+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 8.199h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 9.703h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 8.202h remaining). Live depth≤2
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
status202/release239/hangsynth187/health255/assets264/stocksess51/push300/tmpimage278 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE277 hours 8.232/9.736/8.236 at its probe, TMPIMAGE276 hours 8.254/9.758/8.258 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage278.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7671742,
NONZERO_TOTAL_BYTES_DU 1366818766, ALL_PHASE_DU_TOTAL 1367141597,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 8.199/9.703/8.202,
prior 8.232/9.736/8.236,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status202
tmp/phase-release239 tmp/phase-hangsynth187
tmp/phase-health255 tmp/phase-assets264
tmp/phase-stocksess51 tmp/phase-push300
tmp/phase-tmpimage278
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-hangsynth188
tmp/phase-pitgate47 tmp/phase-assets263
tmp/phase-status201 tmp/phase-health254
tmp/stockxbl/xbl.elf,
delta arithmetic 7671742-7629528=42214,
1366818766-1366776552=42214, 1367141597-1367099383=42214,
29-31=-2, 7-7=0, 22-24=-2,
6793539584, 6476521472,
317018112, -20480, 6793519104, 350269440, 42214,
49811, 40, 3169, 1601, 9618, 6751, 30175, 15427, 23447, 16710, 4710, 17.154, 16.532, 16.408, 14.297,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage278-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage278/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage278-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage278-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage278-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage278-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage278.py`,
`logs/phase-tmpimage278-*.log`.
