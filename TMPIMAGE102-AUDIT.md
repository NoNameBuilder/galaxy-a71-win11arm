# TMPIMAGE102 audit — `tmp/phase-*` census #102 (REPORT ONLY)

Lane TMPIMAGE102. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage102/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage102-*.log`.
Harness: `scripts/test-tmpimage102.py`.

Sources read: `TMPIMAGE101-AUDIT.md` (28 dirs excl. own, 6 nonzero
7624216 B depth≤2 / 1366771240 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.094h /
drivers2 16.598h / pack10 15.098h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS102` sibling snapshot-or-absent
(PRESENT at census probe below, 23110 B, logs 7, scratch ABSENT
at sibling probe).
Primary evidence: `logs/phase-tmpimage102-census.log` (probe
2026-12-12T05:23:55+02:00, cutoff 2026-12-11T05:23:55+02:00);
end listdir re-check `logs/phase-tmpimage102-endprobe.log`
(2026-12-12T05:24:01+02:00, names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status88 audit PRESENT 54635 logs 5 scratch ABSENT;
release83 audit PRESENT 29088 logs 5 scratch ABSENT;
hangsynth79 audit ABSENT logs 6 scratch ABSENT;
shafix67 audit PRESENT 6416 logs 6 scratch ABSENT;
assets102 audit PRESENT 23110 logs 7 scratch ABSENT;
pitgate14 audit PRESENT 8674 logs 6 scratch ABSENT;
push182 audit ABSENT logs 0 scratch PRESENT;
tmpimage102 audit ABSENT logs 1 scratch PRESENT;
status87 audit PRESENT 52461 logs 5 scratch ABSENT;
release82 audit PRESENT 28768 logs 5 scratch ABSENT;
hangsynth78 audit ABSENT logs 5 scratch ABSENT;
shafix66 audit PRESENT 6441 logs 6 scratch ABSENT;
assets101 audit PRESENT 21936 logs 8 scratch ABSENT;
pitgate13 audit PRESENT 8790 logs 6 scratch ABSENT;
push181 audit PRESENT 4026 logs 2 scratch ABSENT;
tmpimage101 audit PRESENT 19331 logs 6 scratch ABSENT;
tmpimage100 audit PRESENT 19829 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-assets102 phase-hangsynth79 phase-pitgate14 phase-push182 phase-release83 phase-shafix67 phase-status88 phase-tmpimage102.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
2 of 7 briefed excl. own (assets102 23110 ACTIVE briefed;
push182 0 ACTIVE briefed;
status88 no dir at its scan slot (audit PRESENT 54635, dir seen
pre-probe, gone by scan/endprobe);
hangsynth79 no dir at snapshot (audit ABSENT);
release83 no dir at snapshot (audit PRESENT 29088);
shafix67 no dir at snapshot (audit PRESENT 6416);
pitgate14 no dir at snapshot (audit PRESENT 8674)).
Own `phase-tmpimage102` excluded from counts.
Churn TMPIMAGE101 probe (05:20:58) -> this probe scan (05:23:55):
`phase-hangsynth79` 0 B, `phase-push181` 3927 B,
`phase-status88` 5149 B dirs gone;
new `phase-assets102` 23110 B, `phase-devsess16` 4045 B,
`phase-push182` 0 B; guard trio + ipa + muperfect unchanged.
Churn volatile during census minutes — snapshot only.
Endprobe churn 05:23:55 -> 05:24:01: `phase-assets102` measured
23110 B in scan gone at endprobe; new `tmp/phase-hangsynth80` dir
mtime 2026-12-12T05:24:00+02:00 present at endprobe (size not
measured endprobe, listdir only); `phase-devsess16` and
`phase-push182` still present at endprobe. Endprobe count
28 excl. own again (-assets102 +hangsynth80 at endprobe).

Disk watch: census-live DF_FREE_LIVE 8211337216 at probe
(census log). TMPIMAGE101 probe token 8217399296, TMPIMAGE100 probe token 8227926016, TMPIMAGE99 probe token 8243363840, TMPIMAGE98 probe token 8242954240, TMPIMAGE97 probe token 8245940224, TMPIMAGE96 probe token 8254791680, TMPIMAGE95 probe token 8260595712, TMPIMAGE94 probe token 8264593408, TMPIMAGE93 probe token 8272564224, TMPIMAGE92 probe token 8273416192 carried here in arithmetic.
Arithmetic: 8211337216-8217399296=-6062080
Arithmetic: 8211337216-8227926016=-16588800
Arithmetic: 8211337216-8243363840=-32026624
Arithmetic: 8211337216-8242954240=-31617024
Arithmetic: 8211337216-8245940224=-34603008
Arithmetic: 8211337216-8254791680=-43454464
Arithmetic: 8211337216-8260595712=-49258496
Arithmetic: 8211337216-8264593408=-53256192
Arithmetic: 8211337216-8272564224=-61227008
Arithmetic: 8211337216-8273416192=-62078976
Live free below TMPIMAGE101 probe by 6062080 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8211337216 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7642295
- NONZERO_TOTAL_BYTES_DU 1366789319
- ALL_PHASE_DU_TOTAL 1367112150
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8211337216

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-101 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage102` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status88/release83/hangsynth79/shafix67/assets102/pitgate14/push182 + own — present as dir at snapshot: assets102 23110, push182 0);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-devsess16,
not briefed ACTIVE this lane; status88/hangsynth79/push181 dirs gone vs TMPIMAGE101, assets102/devsess16/push182 new).

## Delta vs TMPIMAGE101

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE101:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE101 snapshot: `tmp/phase-hangsynth79` 0,
`tmp/phase-push181` 3927, `tmp/phase-status88` 5149.
New at census snapshot: `phase-assets102` 23110,
`phase-devsess16` 4045, `phase-push182` 0.
Phase dirs excl. own 28 -> 28 (0; -3 gone +3 new = 0).
Depth≤2 nonzero total 7624216 -> 7642295 (+18079; new +27155,
gone hangsynth79/push181/status88 -9076,
net +18079).
Arithmetic: 3927+5149=9076
Arithmetic: 23110+4045=27155
Arithmetic: 27155-9076=18079
Arithmetic: 7642295-7624216=18079
Arithmetic: 1366789319-1366771240=18079
Arithmetic: 1367112150-1367094071=18079
Arithmetic: 28-28=0
Arithmetic: 6-6=0
Arithmetic: 22-22=0
Arithmetic: 23110+4045+11997+1668659+117808+5816676=7642295
Arithmetic: 23110+4045+430722241+929689528+117808+6232587=1366789319
Arithmetic: 1366789319+322831=1367112150
DU nonzero total 1366771240 -> 1366789319 (+18079). All-phase du
total 1367094071 -> 1367112150 (+18079). Zero count 22 -> 22
(depth≤2; gone zero hangsynth79/gone nonzero push181/status88, new zero
push182, new nonzero assets102/devsess16).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:23:55. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets102 | 23110 | 23110 | 1 | 2026-12-12T05:23:55+02:00 | 2026-12-12T05:23:55+02:00 | ACTIVE briefed (briefed in-flight; gone at endprobe) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-devsess16 | 4045 | 4045 | 1 | 2026-12-12T05:23:49+02:00 | 2026-12-12T05:23:53+02:00 | ACTIVE-UNKNOWN (<24h, not briefed ACTIVE) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.549h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.045h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.686h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.049h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push182 | 0 | 0 | 0 | 2026-12-12T05:23:45+02:00 | 2026-12-12T05:23:45+02:00 | ZERO (ACTIVE briefed) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs: tmp/phase-status88 tmp/phase-release83 tmp/phase-hangsynth79 tmp/phase-shafix67 tmp/phase-pitgate14 no dir at snapshot scan.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
assets102/push182 at snapshot scan).
Nonzero depth≤2 total 7642295 B; nonzero `du -sb` total
1366789319 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367112150 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.686h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.451h old); touch newest 2026-12-11T19:50:13+02:00 (9.562h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:23:55+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE101/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:23:55 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE101 tokens
(untouched vs TMPIMAGE101); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.045 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.549 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.049 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:23:55+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.045h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.549h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.049h). Live depth≤2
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
status88/release83/hangsynth79/shafix67/assets102/pitgate14/push182/tmpimage102 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE101 hours 15.094/16.598/15.098 at
its probe, TMPIMAGE100 hours 15.132/16.636/15.136 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage102.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7642295,
NONZERO_TOTAL_BYTES_DU 1366789319, ALL_PHASE_DU_TOTAL 1367112150,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.045/16.549/15.049,
prior 15.094/16.598/15.098,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status88
tmp/phase-release83 tmp/phase-hangsynth79
tmp/phase-shafix67 tmp/phase-assets102
tmp/phase-pitgate14 tmp/phase-push182
tmp/phase-tmpimage102 tmp/phase-tmpimage101
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-devsess16 tmp/phase-hangsynth80
tmp/stockxbl/xbl.elf,
delta arithmetic 7642295-7624216=18079,
1366789319-1366771240=18079, 1367112150-1367094071=18079,
28-28=0, 6-6=0, 22-22=0,
3927+5149=9076, 23110+4045=27155, 27155-9076=18079,
8211337216, 8217399296, 8227926016, 8243363840, 8242954240, 8245940224, 8254791680, 8260595712, 8264593408, 8272564224, 8273416192,
54635, 29088, 6416, 23110, 8674, 52461, 28768, 6441, 21936, 8790, 4026, 19331, 19829, 4045, 3927, 5149, 9076, 27155, 18079, 9.686, 9.562, 7.451,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage102-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage102/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage102-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage102-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage102-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage102-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage102.py`,
`logs/phase-tmpimage102-*.log`.
