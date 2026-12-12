# TMPIMAGE103 audit — `tmp/phase-*` census #103 (REPORT ONLY)

Lane TMPIMAGE103. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage103/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage103-*.log`.
Harness: `scripts/test-tmpimage103.py`.

Sources read: `TMPIMAGE102-AUDIT.md` (28 dirs excl. own, 6 nonzero
7642295 B depth≤2 / 1366789319 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.045h /
drivers2 16.549h / pack10 15.049h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS103` sibling snapshot-or-absent
(ABSENT at census probe below, logs 2, scratch PRESENT).
Primary evidence: `logs/phase-tmpimage103-census.log` (probe
2026-12-12T05:25:31+02:00, cutoff 2026-12-11T05:25:31+02:00);
end listdir re-check `logs/phase-tmpimage103-endprobe.log`
(2026-12-12T05:25:36+02:00, names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status89 audit PRESENT 39293 logs 1 scratch PRESENT;
release85 audit ABSENT logs 0 scratch PRESENT;
hangsynth80 audit ABSENT logs 2 scratch PRESENT;
health112 audit PRESENT 16129 logs 15 scratch PRESENT;
assets103 audit ABSENT logs 2 scratch PRESENT;
photorec14 audit ABSENT logs 0 scratch PRESENT;
push183 audit ABSENT logs 0 scratch ABSENT;
tmpimage103 audit ABSENT logs 1 scratch PRESENT;
status88 audit PRESENT 54635 logs 5 scratch ABSENT;
release83 audit PRESENT 29088 logs 5 scratch ABSENT;
hangsynth79 audit ABSENT logs 6 scratch ABSENT;
shafix67 audit PRESENT 6416 logs 6 scratch ABSENT;
assets102 audit PRESENT 23110 logs 8 scratch ABSENT;
pitgate14 audit PRESENT 8674 logs 6 scratch ABSENT;
push182 audit PRESENT 4084 logs 2 scratch ABSENT;
tmpimage102 audit PRESENT 19828 logs 7 scratch ABSENT;
health111 audit PRESENT 16569 logs 19 scratch ABSENT;
photorec13 audit PRESENT 13631 logs 5 scratch ABSENT;
devsess16 audit PRESENT 19898 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-assets103 phase-hangsynth80 phase-health112 phase-photorec14 phase-push183 phase-release85 phase-status89 phase-tmpimage103.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
6 of 7 briefed excl. own (status89 0 ACTIVE briefed;
release85 0 ACTIVE briefed;
hangsynth80 49391 ACTIVE briefed;
health112 4131 ACTIVE briefed;
assets103 2907 ACTIVE briefed;
photorec14 0 ACTIVE briefed;
push183 no dir at snapshot (audit ABSENT, scratch ABSENT)).
Own `phase-tmpimage103` excluded from counts.
Churn TMPIMAGE102 probe (05:23:55) -> this probe scan (05:25:31):
`phase-assets102` 23110 B, `phase-devsess16` 4045 B,
`phase-push182` 0 B dirs gone;
new `phase-assets103` 2907 B, `phase-hangsynth80` 49391 B,
`phase-health112` 4131 B, `phase-photorec14` 0 B,
`phase-release85` 0 B, `phase-status89` 0 B; guard trio + ipa + muperfect unchanged.
Churn volatile during census minutes — snapshot only.
Note `phase-hangsynth80` was already present (size not measured)
at TMPIMAGE102 endprobe 05:24:01; counts below are vs
TMPIMAGE102 snapshot scan, not its endprobe.
Endprobe churn 05:25:31 -> 05:25:36: none; same 31 dirs excl. own
at endprobe (listdir only).

Disk watch: census-live DF_FREE_LIVE 8207339520 at probe
(census log). TMPIMAGE102 probe token 8211337216, TMPIMAGE101 probe token 8217399296, TMPIMAGE100 probe token 8227926016, TMPIMAGE99 probe token 8243363840, TMPIMAGE98 probe token 8242954240, TMPIMAGE97 probe token 8245940224, TMPIMAGE96 probe token 8254791680, TMPIMAGE95 probe token 8260595712, TMPIMAGE94 probe token 8264593408, TMPIMAGE93 probe token 8272564224, TMPIMAGE92 probe token 8273416192 carried here in arithmetic.
Arithmetic: 8207339520-8211337216=-3997696
Arithmetic: 8207339520-8217399296=-10059776
Arithmetic: 8207339520-8227926016=-20586496
Arithmetic: 8207339520-8243363840=-36024320
Arithmetic: 8207339520-8242954240=-35614720
Arithmetic: 8207339520-8245940224=-38600704
Arithmetic: 8207339520-8254791680=-47452160
Arithmetic: 8207339520-8260595712=-53256192
Arithmetic: 8207339520-8264593408=-57253888
Arithmetic: 8207339520-8272564224=-65224704
Arithmetic: 8207339520-8273416192=-66076672
Live free below TMPIMAGE102 probe by 3997696 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8207339520 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7671569
- NONZERO_TOTAL_BYTES_DU 1366818593
- ALL_PHASE_DU_TOTAL 1367141424
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8207339520

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-102 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage103` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status89/release85/hangsynth80/health112/assets103/photorec14/push183 + own — present as dir at snapshot: status89 0, release85 0, hangsynth80 49391, health112 4131, assets103 2907, photorec14 0);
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
not briefed ACTIVE this lane; assets102/devsess16/push182 dirs gone vs TMPIMAGE102, assets103/hangsynth80/health112/photorec14/release85/status89 new).

## Delta vs TMPIMAGE102

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE102:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE102 snapshot: `tmp/phase-assets102` 23110,
`tmp/phase-devsess16` 4045, `tmp/phase-push182` 0.
New at census snapshot: `phase-assets103` 2907,
`phase-hangsynth80` 49391, `phase-health112` 4131,
`phase-photorec14` 0, `phase-release85` 0, `phase-status89` 0.
Phase dirs excl. own 28 -> 31 (+3; -3 gone +6 new = +3).
Depth≤2 nonzero total 7642295 -> 7671569 (+29274; new +56429,
gone assets102/devsess16/push182 -27155,
net +29274).
Arithmetic: 23110+4045+0=27155
Arithmetic: 2907+49391+4131=56429
Arithmetic: 56429-27155=29274
Arithmetic: 7671569-7642295=29274
Arithmetic: 1366818593-1366789319=29274
Arithmetic: 1367141424-1367112150=29274
Arithmetic: 31-28=3
Arithmetic: 7-6=1
Arithmetic: 24-22=2
Arithmetic: 2907+49391+4131+11997+1668659+117808+5816676=7671569
Arithmetic: 2907+49391+4131+430722241+929689528+117808+6232587=1366818593
Arithmetic: 1366818593+322831=1367141424
DU nonzero total 1366789319 -> 1366818593 (+29274). All-phase du
total 1367112150 -> 1367141424 (+29274). Zero count 22 -> 24
(depth≤2; gone zero push182/gone nonzero assets102/devsess16, new zero
photorec14/release85/status89, new nonzero assets103/hangsynth80/health112).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:25:31. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets103 | 2907 | 2907 | 1 | 2026-12-12T05:24:59+02:00 | 2026-12-12T05:24:59+02:00 | ACTIVE briefed |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.522h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.018h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth80 | 49391 | 49391 | 1 | 2026-12-12T05:24:57+02:00 | 2026-12-12T05:24:57+02:00 | ACTIVE briefed |
| tmp/phase-health112 | 4131 | 4131 | 1 | 2026-12-12T05:24:06+02:00 | 2026-12-12T05:24:06+02:00 | ACTIVE briefed |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.712h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.022h remaining) |
| tmp/phase-photorec14 | 0 | 0 | 0 | 2026-12-12T05:25:06+02:00 | 2026-12-12T05:25:06+02:00 | ZERO (ACTIVE briefed) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-release85 | 0 | 0 | 0 | 2026-12-12T05:25:08+02:00 | 2026-12-12T05:25:08+02:00 | ZERO (ACTIVE briefed) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status89 | 0 | 0 | 0 | 2026-12-12T05:24:53+02:00 | 2026-12-12T05:24:53+02:00 | ZERO (ACTIVE briefed) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs: tmp/phase-push183 no dir at snapshot scan.
ASSETS103 sibling audit ABSENT at probe (scratch PRESENT, logs 2); no ASSETS103-AUDIT.md snapshot available this lane.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
6 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7671569 B; nonzero `du -sb` total
1366818593 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367141424 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.712h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.478h old); touch newest 2026-12-11T19:50:13+02:00 (9.588h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:25:31+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE102/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:25:31 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE102 tokens
(untouched vs TMPIMAGE102); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.018 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.522 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.022 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:25:31+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.018h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.522h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.022h). Live depth≤2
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
status89/release85/hangsynth80/health112/assets103/photorec14/push183/tmpimage103 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE102 hours 15.045/16.549/15.049 at
its probe, TMPIMAGE101 hours 15.094/16.598/15.098 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage103.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7671569,
NONZERO_TOTAL_BYTES_DU 1366818593, ALL_PHASE_DU_TOTAL 1367141424,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.018/16.522/15.022,
prior 15.045/16.549/15.049,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status89
tmp/phase-release85 tmp/phase-hangsynth80
tmp/phase-health112 tmp/phase-assets103
tmp/phase-photorec14 tmp/phase-push183
tmp/phase-tmpimage103 tmp/phase-tmpimage102
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets102 tmp/phase-devsess16 tmp/phase-hangsynth79
tmp/stockxbl/xbl.elf,
delta arithmetic 7671569-7642295=29274,
1366818593-1366789319=29274, 1367141424-1367112150=29274,
31-28=3, 7-6=1, 24-22=2,
23110+4045+0=27155, 2907+49391+4131=56429, 56429-27155=29274,
8207339520, 8211337216, 8217399296, 8227926016, 8243363840, 8242954240, 8245940224, 8254791680, 8260595712, 8264593408, 8272564224, 8273416192,
39293, 16129, 54635, 29088, 6416, 23110, 8674, 4084, 19828, 16569, 13631, 19898, 2907, 49391, 4131, 4045, 56429, 29274, 9.712, 9.588, 7.478,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage103-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage103/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage103-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage103-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage103-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage103-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage103.py`,
`logs/phase-tmpimage103-*.log`.
