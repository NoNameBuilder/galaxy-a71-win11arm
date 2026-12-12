# TMPIMAGE282 audit — `tmp/phase-*` census #282 (REPORT ONLY)
Lane TMPIMAGE282. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage282/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage282-*.log`.
Harness: `scripts/test-tmpimage282.py`.
Sources read: `TMPIMAGE281-AUDIT.md` (30 dirs excl. own scan, 7 nonzero
7650833 predecessor token 7650833 B depth≤2 / 1366797857 B du,
23 zero, stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 8.088h /
drivers2 9.592h / pack10 8.091h remaining then at
2026-12-12T12:21:21+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6678147072 at TMPIMAGE281), `ASSETS268-AUDIT.md` sibling
snapshot-or-absent PRESENT 24472 at probe below (logs 10, scratch False).
Primary evidence: `logs/phase-tmpimage282-census.log` (probe
2026-12-12T12:23:12+02:00, cutoff 2026-12-11T12:23:12+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status205 audit ABSENT logs 0 scratch True;
release244 audit ABSENT logs 0 scratch False;
hangsynth191 audit ABSENT logs 5 scratch False;
shafix99 audit PRESENT 4275 logs 7 scratch False;
assets268 audit PRESENT 24472 logs 10 scratch False;
pitgate48 audit PRESENT 11293 logs 6 scratch False;
push303 audit PRESENT 4711 logs 8 scratch False;
tmpimage282 audit ABSENT logs 1 scratch True (own census log at probe).
ACTIVE_NAMES phase-status205 phase-release244 phase-hangsynth191 phase-shafix99 phase-assets268 phase-pitgate48 phase-push303 phase-tmpimage282.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
1 of 7 briefed slots excl. own (phase-status205 present; phase-release244, phase-hangsynth191, phase-shafix99, phase-assets268, phase-pitgate48, phase-push303 no dir at snapshot).
Own `phase-tmpimage282` excluded from counts.
Churn TMPIMAGE281 probe (2026-12-12T12:21:21+02:00) -> this probe scan (2026-12-12T12:23:12+02:00):
`phase-status205` dir new at census snapshot scan vs TMPIMAGE281 census scan;
`phase-assets268`, `phase-health259`, `phase-push303`, `phase-release243` dirs gone vs TMPIMAGE281 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS268 audit PRESENT 24472 at probe (logs 10, scratch False); sibling snapshot recorded (present at probe, was ABSENT at TMPIMAGE281 probe).
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 27 -> 27 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6642286592 at probe
(census log). TMPIMAGE281 probe token 6678147072.
DF_FREE_END 6620573696 at census end (churn during census).
Arithmetic: 7621831-7650833=-29002
Arithmetic: 1366768855-1366797857=-29002
Arithmetic: 1367091686-1367120688=-29002
Arithmetic: 27-30=-3
Arithmetic: 5-7=-2
Arithmetic: 22-23=-1
Arithmetic: 6691-3179-2582-29932=-29002
Arithmetic: 1668659+11997+5816676+117808+6691=7621831
Arithmetic: 929689528+430722241+6232587+117808+6691=1366768855
Arithmetic: 1366768855+322831=1367091686
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+6691=1366768855
Arithmetic: 6642286592-6678147072=-35860480
Arithmetic: 6620573696-6642286592=-21712896
Arithmetic: 6642286592-6716620800=-74334208
Arithmetic: 6678147072-6716620800=-38473728
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 8.088-8.057=0.031
Arithmetic: 9.592-9.561=0.031
Arithmetic: 8.091-8.061=0.030
Live free vs TMPIMAGE281 probe by -35860480 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6642286592 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 27
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7621831
- NONZERO_TOTAL_BYTES_DU 1366768855
- ALL_PHASE_DU_TOTAL 1367091686
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6642286592
- DF_FREE_END 6620573696

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-281 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage282` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status205/release244/hangsynth191/shafix99/assets268/pitgate48/push303 + own — tmp/phase-status205 tmp/phase-release244 tmp/phase-hangsynth191 tmp/phase-shafix99 tmp/phase-assets268 tmp/phase-pitgate48 tmp/phase-push303 tmp/phase-tmpimage282 — 1 of 7 briefed present at snapshot scan: status205);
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

## Delta vs TMPIMAGE281

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE281:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-status205` (6691 nonzero, ACTIVE briefed). Gone vs TMPIMAGE281 census scan: `phase-assets268` (3179 nonzero), `phase-health259` (0 zero), `phase-push303` (2582 nonzero), `phase-release243` (29932 nonzero). Changed guard/ipa/muperfect: none.
Phase dirs excl. own 30 -> 27 (-3; +1 new (status205) -4 gone (assets268, health259, push303, release243) = -3; scan snapshot 27, census end 27).
Depth≤2 nonzero total 7650833 -> 7621831 (-29002; status205 0 -> 6691 new, assets268 3179 -> 0 gone, push303 2582 -> 0 gone, release243 29932 -> 0 gone, health259 zero gone, new nonzero +1 dir, gone nonzero -3 dir, net nonzero -2 (7 -> 5), net zero -1 (23 -> 22), guard/ipa/muperfect delta 0, net -29002).
DU nonzero total 1366797857 -> 1366768855 (-29002). All-phase du
total 1367120688 -> 1367091686 (-29002). Zero count 23 -> 22
(depth≤2; gone zero health259 -1 zero, new nonzero status205 no zero effect, gone nonzero assets268/push303/release243 no zero effect, net -1; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS268 audit PRESENT 24472 at probe (logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE281 audit PRESENT (see prior census). Status205 audit ABSENT at probe (logs 0, scratch True); release244 ABSENT at probe (logs 0, scratch False); hangsynth191 ABSENT at probe (logs 5, scratch False); shafix99 PRESENT at probe (4275, logs 7, scratch False); assets268 PRESENT at probe (24472, logs 10, scratch False); pitgate48 PRESENT at probe (11293, logs 6, scratch False); push303 PRESENT at probe (4711, logs 8, scratch False). Endprobe churn 0 (27 -> 27).
Briefed-ACTIVE absent dirs at scan: tmp/phase-release244, tmp/phase-hangsynth191, tmp/phase-shafix99, tmp/phase-assets268, tmp/phase-pitgate48, tmp/phase-push303 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status205.
Guard trio fd10/drivers2/pack10 remaining then 8.088/9.592/8.091 at TMPIMAGE281 probe -> now 8.057/9.561/8.061 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:23:12+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.118h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.186h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.487h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.735h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.423h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.561h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 8.057h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.393h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.393h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.392h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.390h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 16.674h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.386h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.387h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.386h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 8.061h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.039h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.937h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.338h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.338h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.337h) |
| tmp/phase-status205 | 6691 | 6691 | 1 | 2026-12-12T12:23:08+02:00 | 2026-12-12T12:23:08+02:00 | ACTIVE briefed (<24h, 0.001h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.337h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.550h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.937h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.037h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.347h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release244, tmp/phase-hangsynth191, tmp/phase-shafix99, tmp/phase-assets268, tmp/phase-pitgate48, tmp/phase-push303 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status205.
Endprobe churn: scan 27 -> census end 27 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS268 sibling audit PRESENT 24472 at probe (logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 27 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
1 of 7 briefed slots excl. own at snapshot scan; census end 27 excl. own).
Nonzero depth≤2 total 7621831 B; nonzero `du -sb` total
1366768855 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367091686 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.296h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (16.674h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.439h old); touch newest 2026-12-11T19:50:13+02:00 (16.550h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:23:12+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE281/TMPIMAGE280/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:23:12+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE281 tokens
(untouched vs TMPIMAGE281); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 8.057 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.561 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 8.061 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:23:12+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 8.057h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 9.561h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 8.061h remaining). Live depth≤2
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
status205/release244/hangsynth191/shafix99/assets268/pitgate48/push303/tmpimage282 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE281 hours 8.088/9.592/8.091 at its probe, TMPIMAGE280 hours 8.127/9.631/8.131 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage282.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 27, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7621831,
NONZERO_TOTAL_BYTES_DU 1366768855, ALL_PHASE_DU_TOTAL 1367091686,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 8.057/9.561/8.061,
prior 8.088/9.592/8.091,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status205
tmp/phase-release244 tmp/phase-hangsynth191
tmp/phase-shafix99 tmp/phase-assets268
tmp/phase-pitgate48 tmp/phase-push303
tmp/phase-tmpimage282
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets268
tmp/phase-health259 tmp/phase-push303
tmp/phase-release243
tmp/stockxbl/xbl.elf,
delta arithmetic 7621831-7650833=-29002,
1366768855-1366797857=-29002, 1367091686-1367120688=-29002,
27-30=-3, 5-7=-2, 22-23=-1,
6642286592, 6678147072,
-35860480, -21712896, 6620573696, -74334208, -29002,
6691, 3179, 2582, 29932, 24472, 4275, 11293, 4711, 17.296, 16.674, 16.550, 14.439,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage282-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage282/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage282-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage282-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage282-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage282-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage282.py`,
`logs/phase-tmpimage282-*.log`.
