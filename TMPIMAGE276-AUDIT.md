# TMPIMAGE276 audit — `tmp/phase-*` census #276 (REPORT ONLY)
Lane TMPIMAGE276. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage276/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage276-*.log`.
Harness: `scripts/test-tmpimage276.py`.
Sources read: `TMPIMAGE275-AUDIT.md` (30 dirs excl. own scan, 5 nonzero
7618665 predecessor token 7618665 B depth≤2 / 1366765689 B du,
25 zero, stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 8.292h /
drivers2 9.796h / pack10 8.296h remaining then at
2026-12-12T12:09:07+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6518026240 at TMPIMAGE275), `ASSETS262-AUDIT.md` sibling
snapshot-or-absent (PRESENT 21905 at probe below, logs 10, scratch False).
Primary evidence: `logs/phase-tmpimage276-census.log` (probe
2026-12-12T12:11:24+02:00, cutoff 2026-12-11T12:11:24+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status201 audit ABSENT logs 3 scratch True;
release238 audit PRESENT 30086 logs 1 scratch True;
hangsynth186 audit ABSENT logs 6 scratch False;
health253 audit PRESENT 15329 logs 20 scratch False;
assets262 audit PRESENT 21905 logs 10 scratch False;
photorec47 audit PRESENT 12540 logs 6 scratch False;
push299 audit ABSENT logs 4 scratch True;
tmpimage276 audit ABSENT logs 1 scratch True (own census log at probe).
ACTIVE_NAMES phase-status201 phase-release238 phase-hangsynth186 phase-health253 phase-assets262 phase-photorec47 phase-push299 phase-tmpimage276.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-status201, phase-release238, phase-push299 present; phase-hangsynth186, phase-health253, phase-assets262, phase-photorec47 no dir at snapshot).
Own `phase-tmpimage276` excluded from counts.
Churn TMPIMAGE275 probe (2026-12-12T12:09:07+02:00) -> this probe scan (2026-12-12T12:11:24+02:00):
`phase-release238`, `phase-status201` dirs new at census snapshot scan vs TMPIMAGE275 census scan;
`phase-assets261`, `phase-hangsynth186`, `phase-shafix98` dirs gone vs TMPIMAGE275 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS262 audit PRESENT 21905 at probe (logs 10, scratch False); sibling snapshot recorded (PRESENT at probe).
Churn volatile during census minutes — snapshot only. Pre-probe listing minutes before probe had `phase-health253` / `phase-assets262` dirs (cleaned before census scan; health253/assets262 audits PRESENT at probe, scratch False); `phase-status201` audit ABSENT at probe (logs 3, scratch True).
Endprobe churn: dir list 29 -> 29 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6495203328 at probe
(census log). TMPIMAGE275 probe token 6518026240.
DF_FREE_END 6495088640 at census end (churn during census).
Arithmetic: 7626948-7618665=8283
Arithmetic: 1366773972-1366765689=8283
Arithmetic: 1367096803-1367088520=8283
Arithmetic: 29-30=-1
Arithmetic: 6-5=1
Arithmetic: 23-25=-2
Arithmetic: 2190+9618-3525=8283
Arithmetic: 1668659+11997+5816676+117808+2190+9618=7626948
Arithmetic: 430722241+929689528+6232587+117808+2190+9618=1366773972
Arithmetic: 1366773972+322831=1367096803
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+2190=1366764354
Arithmetic: 1366764354+9618=1366773972
Arithmetic: 6495203328-6518026240=-22822912
Arithmetic: 6495088640-6495203328=-114688
Arithmetic: 6495203328-6495490048=-286720
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 8.292-8.254=0.038
Arithmetic: 9.796-9.758=0.038
Arithmetic: 8.296-8.258=0.038
Live free vs TMPIMAGE275 probe by -22822912 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6495203328 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7626948
- NONZERO_TOTAL_BYTES_DU 1366773972
- ALL_PHASE_DU_TOTAL 1367096803
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6495203328
- DF_FREE_END 6495088640

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-275 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage276` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status201/release238/hangsynth186/health253/assets262/photorec47/push299 + own — tmp/phase-status201 tmp/phase-release238 tmp/phase-hangsynth186 tmp/phase-health253 tmp/phase-assets262 tmp/phase-photorec47 tmp/phase-push299 tmp/phase-tmpimage276 — 3 of 7 briefed present at snapshot scan: status201, release238, push299);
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

## Delta vs TMPIMAGE275

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE275:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-release238` (2190 nonzero, ACTIVE briefed), `phase-status201` (9618 nonzero, ACTIVE briefed). Gone vs TMPIMAGE275 census scan: `phase-assets261` (3525 nonzero), `phase-hangsynth186` (0 zero), `phase-shafix98` (0 zero). Changed guard/ipa/muperfect: none.
Phase dirs excl. own 30 -> 29 (-1; +2 new (release238, status201) -3 gone (assets261, hangsynth186, shafix98) = -1; scan snapshot 29, census end 29).
Depth≤2 nonzero total 7618665 -> 7626948 (+8283; release238 0 -> 2190 new, status201 0 -> 9618 new, assets261 3525 -> 0 gone, hangsynth186/shafix98 zero no size effect, new nonzero +2 dir, gone nonzero -1 dir, net nonzero +1 (5 -> 6), net zero -2 (25 -> 23), guard/ipa/muperfect delta 0, net +8283).
DU nonzero total 1366765689 -> 1366773972 (+8283). All-phase du
total 1367088520 -> 1367096803 (+8283). Zero count 25 -> 23
(depth≤2; gone nonzero assets261 -1 zero effect, gone zero hangsynth186/shafix98 -2 zero, new nonzero release238/status201 no zero effect, net -2; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS262 audit PRESENT 21905 at probe (logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE275 audit PRESENT (see prior census). Status201 audit ABSENT at probe (logs 3, scratch True); release238 PRESENT at probe (30086, logs 1, scratch True); hangsynth186 ABSENT at probe (logs 6, scratch False); health253 PRESENT at probe (15329, logs 20, scratch False); assets262 PRESENT at probe (21905, logs 10, scratch False); photorec47 PRESENT at probe (12540, logs 6, scratch False); push299 ABSENT at probe (logs 4, scratch True). Endprobe churn 0 (29 -> 29).
Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth186, tmp/phase-health253, tmp/phase-assets262, tmp/phase-photorec47 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status201, tmp/phase-release238, tmp/phase-push299.
Guard trio fd10/drivers2/pack10 remaining then 8.292/9.796/8.296 at TMPIMAGE275 probe -> now 8.254/9.758/8.258 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:11:24+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.921h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 4.990h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.291h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.538h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.227h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.758h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 8.254h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.197h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.196h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.195h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.195h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 16.477h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.189h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.191h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.189h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 8.258h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.842h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.740h) |
| tmp/phase-push299 | 0 | 0 | 0 | 2026-12-12T12:09:04+02:00 | 2026-12-12T12:09:04+02:00 | ZERO (ACTIVE briefed <24h, 0.039h) |
| tmp/phase-release238 | 2190 | 2190 | 1 | 2026-12-12T12:10:59+02:00 | 2026-12-12T12:10:59+02:00 | ACTIVE briefed (<24h, 0.007h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.141h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.141h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.141h) |
| tmp/phase-status201 | 9618 | 9618 | 3 | 2026-12-12T12:11:03+02:00 | 2026-12-12T12:11:03+02:00 | ACTIVE briefed (<24h, 0.006h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.140h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.353h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.740h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.841h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.150h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth186, tmp/phase-health253, tmp/phase-assets262, tmp/phase-photorec47 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status201, tmp/phase-release238, tmp/phase-push299.
Endprobe churn: scan 29 -> census end 29 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS262 sibling audit PRESENT 21905 at probe (logs 10, scratch False at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 29 excl. own).
Nonzero depth≤2 total 7626948 B; nonzero `du -sb` total
1366773972 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367096803 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.099h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (16.477h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.242h old); touch newest 2026-12-11T19:50:13+02:00 (16.353h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:11:24+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE275/TMPIMAGE274/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:11:24+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE275 tokens
(untouched vs TMPIMAGE275); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 8.254 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.758 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 8.258 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:11:24+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 8.254h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 9.758h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 8.258h remaining). Live depth≤2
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
status201/release238/hangsynth186/health253/assets262/photorec47/push299/tmpimage276 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE275 hours 8.292/9.796/8.296 at its probe, TMPIMAGE274 hours 8.318/9.822/8.321 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage276.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7626948,
NONZERO_TOTAL_BYTES_DU 1366773972, ALL_PHASE_DU_TOTAL 1367096803,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 8.254/9.758/8.258,
prior 8.292/9.796/8.296,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status201
tmp/phase-release238 tmp/phase-hangsynth186
tmp/phase-health253 tmp/phase-assets262
tmp/phase-photorec47 tmp/phase-push299
tmp/phase-tmpimage276
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets261
tmp/phase-shafix98 tmp/phase-hangsynth186
tmp/stockxbl/xbl.elf,
delta arithmetic 7626948-7618665=8283,
1366773972-1366765689=8283, 1367096803-1367088520=8283,
29-30=-1, 6-5=1, 23-25=-2,
6495203328, 6518026240,
-22822912, -114688, 6495088640, -286720, 8283,
30086, 21905, 15329, 12540, 2190, 9618, 3525, 17.099, 16.477, 16.353, 14.242,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage276-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage276/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage276-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage276-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage276-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage276-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage276.py`,
`logs/phase-tmpimage276-*.log`.
