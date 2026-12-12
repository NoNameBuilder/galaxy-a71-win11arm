# TMPIMAGE79 audit — `tmp/phase-*` census #79 (REPORT ONLY)

Lane TMPIMAGE79. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage79/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage79-*.log`. Harness:
`scripts/test-tmpimage79.py`.

Sources read: `TMPIMAGE78-AUDIT.md` (26 dirs excl. own, 4 nonzero
7615140 B depth≤2 / 1366762164 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.691h /
drivers2 17.195h / pack10 15.695h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS82-AUDIT.md` sibling
snapshot-or-absent (PRESENT 16996 B at census probe below, logs 3,
scratch PRESENT; carried DF tokens TMPIMAGE78 probe 8367316992,
ASSETS82 start 8361074688, ASSETS82 end 8359256064, TMPIMAGE77 probe
8362643456, ASSETS81 start 8364392448, ASSETS81 end 8364212224),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage79-census.log` (probe
2026-12-12T04:46:34+02:00, cutoff 2026-12-11T04:46:34+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
status75 audit ABSENT logs 1 scratch PRESENT;
release66 audit PRESENT 30186 logs 1 scratch PRESENT;
assets82 audit PRESENT 16996 logs 3 scratch PRESENT;
health93 audit ABSENT logs 1 scratch PRESENT;
hangsynth66 audit ABSENT logs 0 scratch PRESENT;
hangrc2 audit PRESENT 3722 logs 2 scratch PRESENT;
push168 audit ABSENT logs 3 scratch ABSENT;
tmpimage79 audit ABSENT logs 1 scratch PRESENT;
tmpimage78 audit PRESENT 17961 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status75 phase-release66 phase-assets82
phase-health93 phase-hangsynth66 phase-hangrc2 phase-push168
phase-tmpimage79.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
6 of 7 briefed excl. own (status75 13023 ACTIVE;
release66 0 ACTIVE briefed zero; assets82 2868 ACTIVE;
health93 0 ACTIVE briefed zero; hangsynth66 28892 ACTIVE;
hangrc2 0 ACTIVE briefed zero; push168 no dir at snapshot;
audits present for release66/assets82/hangrc2/tmpimage78, absent for
status75/health93/hangsynth66/push168/tmpimage79, as above).
Own `phase-tmpimage79` excluded from counts.
Churn TMPIMAGE78 probe (04:45:10) -> this probe (04:46:34):
`phase-status74` 0 B dir gone;
new `phase-assets82` 2868 B (ACTIVE briefed);
new `phase-hangrc2` 0 B (ACTIVE briefed zero);
new `phase-hangsynth66` 28892 B (ACTIVE briefed);
new `phase-health93` 0 B (ACTIVE briefed zero);
new `phase-release66` 0 B (ACTIVE briefed zero);
new `phase-status75` 13023 B (ACTIVE briefed).
Churn volatile during census minutes — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8350412800 at probe
(census log). TMPIMAGE78 probe token 8367316992, ASSETS82 start
token 8361074688, ASSETS82 end token 8359256064, TMPIMAGE77 probe
token 8362643456, ASSETS81 start token 8364392448, ASSETS81 end
token 8364212224 carried here in arithmetic (older tokens in
TMPIMAGE78).
Arithmetic: 8350412800-8367316992=-16904192
Arithmetic: 8350412800-8361074688=-10661888
Arithmetic: 8350412800-8359256064=-8843264
Arithmetic: 8350412800-8362643456=-12230656
Arithmetic: 8350412800-8364392448=-13979648
Arithmetic: 8350412800-8364212224=-13799424
Live free below TMPIMAGE78 probe by 16904192 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8350412800 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7659923
- NONZERO_TOTAL_BYTES_DU 1366806947
- ALL_PHASE_DU_TOTAL 1367129778
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-78 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2, and briefed `phase-hangrc2`/`phase-health93`/
`phase-release66` 0). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage79` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status75/release66/assets82/
health93/hangsynth66/hangrc2/push168 + own — present as dir at snapshot: status75 13023,
release66 0, assets82 2868,
health93 0, hangsynth66 28892,
hangrc2 0);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa,
not briefed ACTIVE this lane; status74
gone vs TMPIMAGE78, assets82/hangrc2/hangsynth66/health93/
release66/status75 ACTIVE briefed new, push168 briefed no dir).

## Delta vs TMPIMAGE78

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE78:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE78 snapshot: `tmp/phase-status74` 0.
New at census snapshot: `phase-assets82` 2868 (ACTIVE briefed),
`phase-hangrc2` 0 (ACTIVE briefed zero),
`phase-hangsynth66` 28892 (ACTIVE briefed),
`phase-health93` 0 (ACTIVE briefed zero),
`phase-release66` 0 (ACTIVE briefed zero),
`phase-status75` 13023 (ACTIVE briefed).
Phase dirs excl. own 26 -> 31 (+6 new -1 gone).
Depth≤2 nonzero total 7615140 -> 7659923 (+44783; new assets82
+2868, new hangsynth66 +28892, new status75 +13023, gone status74
+0, net +44783).
Arithmetic: 2868+13023+28892=44783
Arithmetic: 2868+28892+13023=44783
Arithmetic: 44783-44783=0
Arithmetic: 7659923-7615140=44783
Arithmetic: 1366806947-1366762164=44783
Arithmetic: 1367129778-1367084995=44783
Arithmetic: 31-26=5
Arithmetic: 7-4=3
Arithmetic: 24-22=2
Arithmetic: 11997+1668659+117808+5816676+2868+28892+13023=7659923
Arithmetic: 430722241+929689528+117808+6232587+2868+28892+13023=1366806947
Arithmetic: 1366806947+322831=1367129778
DU nonzero total 1366762164 -> 1366806947 (+44783). All-phase du
total 1367084995 -> 1367129778 (+44783). Zero count 22 -> 24
(depth≤2; gone zero status74, new zero hangrc2/health93/release66,
new nonzero assets82/hangsynth66/status75).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:46:34. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets82 | 2868 | 2868 | 1 | 2026-12-12T04:45:13+02:00 | 2026-12-12T04:45:13+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.172h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.668h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangrc2 | 0 | 0 | 0 | 2026-12-12T04:46:14+02:00 | 2026-12-12T04:46:14+02:00 | ACTIVE briefed zero (briefed in-flight, ZERO depth≤2) |
| tmp/phase-hangsynth66 | 28892 | 28892 | 1 | 2026-12-12T04:46:27+02:00 | 2026-12-12T04:46:27+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-health93 | 0 | 0 | 0 | 2026-12-12T04:46:11+02:00 | 2026-12-12T04:46:11+02:00 | ACTIVE briefed zero (briefed in-flight, ZERO depth≤2) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.063h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.671h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-release66 | 0 | 0 | 0 | 2026-12-12T04:46:17+02:00 | 2026-12-12T04:46:17+02:00 | ACTIVE briefed zero (briefed in-flight, ZERO depth≤2) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status75 | 13023 | 13023 | 1 | 2026-12-12T04:46:06+02:00 | 2026-12-12T04:46:06+02:00 | ACTIVE briefed (briefed in-flight) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
status75/release66/assets82/health93/hangsynth66/hangrc2 at snapshot).
Nonzero depth≤2 total 7659923 B; nonzero `du -sb` total
1366806947 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367129778 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.063h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(6.828h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:46:34+02:00. All `du -sb` rc0, no
timeout/partial (DU_PARTIALS []).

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

Carried from TMPIMAGE78/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:46:34 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE78 tokens
(untouched vs TMPIMAGE78); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.668 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.172 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.671 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:46:34+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.668h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.172h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.671h). Live depth≤2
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
status75/release66/assets82/health93/hangsynth66/hangrc2/push168/tmpimage79 unless superseded explicitly); G4 path ≠ tmp/stockxbl
and tmp/stockxbl/xbl.elf (4194304) still present untouched;
G5 coordinator approval; G6 drivers2 only — confirm
vendor/drivers pristine copy suffices (moorea-pristine
re-extraction source caution) else HOLD. Then spec words
only: `rm -rf -- <exact path>` per TMPRECLAIM1. NOT executed
this lane. RECLAIMABLE-GUARD-SPEC only after crossing+G1..G6.
Token: reclaim-after-crossings+G1..G6

Note for a future census: 2026-12-11-evening dirs cross 24h
on 2026-12-12 evening if owners do not clean them first
(ipa 19:42:46, touch 19:50:13, then fd10/pack10 20:26,
checkfix 20:39, winhostspec 21:20, drivers2 guard 21:56) —
re-census then. Prior TMPIMAGE78 hours 15.691/17.195/15.695 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage79.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7659923,
NONZERO_TOTAL_BYTES_DU 1366806947, ALL_PHASE_DU_TOTAL 1367129778,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.668/17.172/15.671,
prior 15.691/17.195/15.695,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status75
tmp/phase-release66 tmp/phase-assets82
tmp/phase-health93 tmp/phase-hangsynth66
tmp/phase-hangrc2 tmp/phase-push168
tmp/phase-tmpimage79 tmp/phase-tmpimage78
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-assets82
tmp/phase-hangsynth66 tmp/phase-push168
tmp/stockxbl/xbl.elf,
delta arithmetic 7659923-7615140=44783,
1366806947-1366762164=44783, 1367129778-1367084995=44783,
31-26=5, 7-4=3, 24-22=2,
2868+13023+28892=44783, 2868+28892+13023=44783,
8350412800, 8367316992, 8361074688, 8359256064, 8362643456, 8364392448, 8364212224,
30186, 16996, 3722, 17961, 2868, 28892, 13023, 44783,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage79-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage79/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage79-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage79-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage79-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage79-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage79.py`,
`logs/phase-tmpimage79-*.log`.
