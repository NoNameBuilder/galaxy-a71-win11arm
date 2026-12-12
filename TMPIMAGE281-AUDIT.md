# TMPIMAGE281 audit — `tmp/phase-*` census #281 (REPORT ONLY)
Lane TMPIMAGE281. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage281/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage281-*.log`.
Harness: `scripts/test-tmpimage281.py`.
Sources read: `TMPIMAGE280-AUDIT.md` (29 dirs excl. own scan, 6 nonzero
7650666 predecessor token 7650666 B depth≤2 / 1366797690 B du,
23 zero, stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 8.127h /
drivers2 9.631h / pack10 8.131h remaining then at
2026-12-12T12:18:58+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6716620800 at TMPIMAGE280), `ASSETS268-AUDIT.md` sibling
snapshot-or-absent (ABSENT at probe below, logs 1, scratch True).
Primary evidence: `logs/phase-tmpimage281-census.log` (probe
2026-12-12T12:21:21+02:00, cutoff 2026-12-11T12:21:21+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status204 audit PRESENT 54330 logs 2 scratch False;
release243 audit PRESENT 30357 logs 1 scratch True;
hangsynth190 audit ABSENT logs 5 scratch False;
health259 audit ABSENT logs 17 scratch True;
assets268 audit ABSENT logs 1 scratch True;
stockready53 audit PRESENT 14131 logs 6 scratch False;
push303 audit ABSENT logs 1 scratch True;
tmpimage281 audit ABSENT logs 1 scratch True (own census log at probe).
ACTIVE_NAMES phase-status204 phase-release243 phase-hangsynth190 phase-health259 phase-assets268 phase-stockready53 phase-push303 phase-tmpimage281.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed slots excl. own (phase-release243, phase-health259, phase-assets268, phase-push303 present; phase-status204, phase-hangsynth190, phase-stockready53 no dir at snapshot).
Own `phase-tmpimage281` excluded from counts.
Churn TMPIMAGE280 probe (2026-12-12T12:18:58+02:00) -> this probe scan (2026-12-12T12:21:21+02:00):
`phase-assets268`, `phase-health259`, `phase-push303`, `phase-release243` dirs new at census snapshot scan vs TMPIMAGE280 census scan;
`phase-assets266`, `phase-hangsynth190`, `phase-push302` dirs gone vs TMPIMAGE280 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS268 audit ABSENT at probe (logs 1, scratch True); sibling snapshot recorded (absent at probe).
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 30 -> 30 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6678147072 at probe
(census log). TMPIMAGE280 probe token 6716620800.
DF_FREE_END 6678056960 at census end (churn during census).
Arithmetic: 7650833-7650666=167
Arithmetic: 1366797857-1366797690=167
Arithmetic: 1367120688-1367120521=167
Arithmetic: 30-29=1
Arithmetic: 7-6=1
Arithmetic: 23-23=0
Arithmetic: 3179+2582+29932-3164-32362=167
Arithmetic: 1668659+11997+5816676+117808+3179+2582+29932=7650833
Arithmetic: 929689528+430722241+6232587+117808+3179+2582+29932=1366797857
Arithmetic: 1366797857+322831=1367120688
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+3179=1366765343
Arithmetic: 1366765343+2582=1366767925
Arithmetic: 1366767925+29932=1366797857
Arithmetic: 6678147072-6716620800=-38473728
Arithmetic: 6678056960-6678147072=-90112
Arithmetic: 6678147072-6716145664=-37998592
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 8.127-8.088=0.039
Arithmetic: 9.631-9.592=0.039
Arithmetic: 8.131-8.091=0.040
Live free vs TMPIMAGE280 probe by -38473728 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6678147072 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7650833
- NONZERO_TOTAL_BYTES_DU 1366797857
- ALL_PHASE_DU_TOTAL 1367120688
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6678147072
- DF_FREE_END 6678056960

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-280 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage281` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status204/release243/hangsynth190/health259/assets268/stockready53/push303 + own — tmp/phase-status204 tmp/phase-release243 tmp/phase-hangsynth190 tmp/phase-health259 tmp/phase-assets268 tmp/phase-stockready53 tmp/phase-push303 tmp/phase-tmpimage281 — 4 of 7 briefed present at snapshot scan: release243, health259, assets268, push303);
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

## Delta vs TMPIMAGE280

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE280:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets268` (3179 nonzero, ACTIVE briefed), `phase-health259` (0 zero, ACTIVE briefed), `phase-push303` (2582 nonzero, ACTIVE briefed), `phase-release243` (29932 nonzero, ACTIVE briefed). Gone vs TMPIMAGE280 census scan: `phase-assets266` (3164 nonzero), `phase-hangsynth190` (32362 nonzero), `phase-push302` (0 zero). Changed guard/ipa/muperfect: none.
Phase dirs excl. own 29 -> 30 (+1; +4 new (assets268, health259, push303, release243) -3 gone (assets266, hangsynth190, push302) = +1; scan snapshot 30, census end 30).
Depth≤2 nonzero total 7650666 -> 7650833 (+167; assets268 0 -> 3179 new, push303 0 -> 2582 new, release243 0 -> 29932 new, health259 zero new, assets266 3164 -> 0 gone, hangsynth190 32362 -> 0 gone, push302 zero gone, new nonzero +3 dir, gone nonzero -2 dir, net nonzero +1 (6 -> 7), net zero 0 (23 -> 23), guard/ipa/muperfect delta 0, net +167).
DU nonzero total 1366797690 -> 1366797857 (+167). All-phase du
total 1367120521 -> 1367120688 (+167). Zero count 23 -> 23
(depth≤2; new zero health259 +1 zero, new nonzero assets268/push303/release243 no zero effect, gone zero push302 -1 zero, gone nonzero assets266/hangsynth190 no zero effect, net 0; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS268 audit ABSENT at probe (logs 1, scratch True at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE280 audit PRESENT (see prior census). Status204 audit PRESENT at probe (54330, logs 2, scratch False); release243 PRESENT at probe (30357, logs 1, scratch True); hangsynth190 ABSENT at probe (logs 5, scratch False); health259 ABSENT at probe (logs 17, scratch True); assets268 ABSENT at probe (logs 1, scratch True); stockready53 PRESENT at probe (14131, logs 6, scratch False); push303 ABSENT at probe (logs 1, scratch True). Endprobe churn 0 (30 -> 30).
Briefed-ACTIVE absent dirs at scan: tmp/phase-status204, tmp/phase-hangsynth190, tmp/phase-stockready53 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-release243, tmp/phase-health259, tmp/phase-assets268, tmp/phase-push303.
Guard trio fd10/drivers2/pack10 remaining then 8.127/9.631/8.131 at TMPIMAGE280 probe -> now 8.088/9.592/8.091 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:21:21+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.087h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.156h) |
| tmp/phase-assets268 | 3179 | 3179 | 1 | 2026-12-12T12:21:06+02:00 | 2026-12-12T12:21:06+02:00 | ACTIVE briefed (<24h, 0.004h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.457h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.704h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.393h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.592h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 8.088h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.363h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.362h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.361h) |
| tmp/phase-health259 | 0 | 0 | 0 | 2026-12-12T12:20:23+02:00 | 2026-12-12T12:20:23+02:00 | ZERO (ACTIVE briefed <24h, 0.016h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.361h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 16.643h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.356h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.357h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.355h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 8.091h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.008h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.906h) |
| tmp/phase-push303 | 2582 | 2582 | 1 | 2026-12-12T12:21:05+02:00 | 2026-12-12T12:21:17+02:00 | ACTIVE briefed (<24h, 0.001h) |
| tmp/phase-release243 | 29932 | 29932 | 1 | 2026-12-12T12:20:54+02:00 | 2026-12-12T12:20:54+02:00 | ACTIVE briefed (<24h, 0.008h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.307h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.307h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.307h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.306h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.519h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.907h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.007h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.316h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status204, tmp/phase-hangsynth190, tmp/phase-stockready53 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-release243, tmp/phase-health259, tmp/phase-assets268, tmp/phase-push303.
Endprobe churn: scan 30 -> census end 30 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS268 sibling audit ABSENT at probe (logs 1, scratch True at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
4 of 7 briefed slots excl. own at snapshot scan; census end 30 excl. own).
Nonzero depth≤2 total 7650833 B; nonzero `du -sb` total
1366797857 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367120688 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.265h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (16.643h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.408h old); touch newest 2026-12-11T19:50:13+02:00 (16.519h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:21:21+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE280/TMPIMAGE279/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:21:21+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE280 tokens
(untouched vs TMPIMAGE280); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 8.088 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.592 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 8.091 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:21:21+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 8.088h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 9.592h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 8.091h remaining). Live depth≤2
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
status204/release243/hangsynth190/health259/assets268/stockready53/push303/tmpimage281 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE280 hours 8.127/9.631/8.131 at its probe, TMPIMAGE279 hours 8.165/9.669/8.169 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage281.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7650833,
NONZERO_TOTAL_BYTES_DU 1366797857, ALL_PHASE_DU_TOTAL 1367120688,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 8.088/9.592/8.091,
prior 8.127/9.631/8.131,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status204
tmp/phase-release243 tmp/phase-hangsynth190
tmp/phase-health259 tmp/phase-assets268
tmp/phase-stockready53 tmp/phase-push303
tmp/phase-tmpimage281
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets266
tmp/phase-hangsynth190 tmp/phase-push302
tmp/stockxbl/xbl.elf,
delta arithmetic 7650833-7650666=167,
1366797857-1366797690=167, 1367120688-1367120521=167,
30-29=1, 7-6=1, 23-23=0,
6678147072, 6716620800,
-38473728, -90112, 6678056960, -37998592, 167,
3179, 2582, 29932, 3164, 32362, 54330, 30357, 14131, 17.265, 16.643, 16.519, 14.408,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage281-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage281/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage281-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage281-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage281-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage281-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage281.py`,
`logs/phase-tmpimage281-*.log`.
