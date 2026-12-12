# TMPIMAGE104 audit — `tmp/phase-*` census #104 (REPORT ONLY)

Lane TMPIMAGE104. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage104/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage104-*.log`.
Harness: `scripts/test-tmpimage104.py`.

Sources read: `TMPIMAGE103-AUDIT.md` (31 dirs excl. own, 7 nonzero
7671569 B depth≤2 / 1366818593 B du at its snapshot, 24 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.018h /
drivers2 16.522h / pack10 15.022h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS103` sibling snapshot-or-absent
(PRESENT at census probe below, 20588 B, logs 5, scratch PRESENT).
Primary evidence: `logs/phase-tmpimage104-census.log` (probe
2026-12-12T05:26:48+02:00, cutoff 2026-12-11T05:26:48+02:00);
end listdir re-check `logs/phase-tmpimage104-endprobe.log`
(2026-12-12T05:26:55+02:00, names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status90 audit ABSENT logs 0 scratch ABSENT;
release85 audit PRESENT 29693 logs 5 scratch ABSENT;
hangsynth81 audit ABSENT logs 0 scratch ABSENT;
health113 audit ABSENT logs 15 scratch PRESENT;
assets103 audit PRESENT 20588 logs 5 scratch PRESENT;
phoneready16 audit PRESENT 9501 logs 1 scratch ABSENT;
push183 audit ABSENT logs 0 scratch ABSENT;
tmpimage104 audit ABSENT logs 1 scratch PRESENT;
status89 audit PRESENT 39335 logs 5 scratch ABSENT;
release83 audit PRESENT 29088 logs 5 scratch ABSENT;
hangsynth80 audit ABSENT logs 6 scratch ABSENT;
health112 audit PRESENT 16129 logs 18 scratch ABSENT;
tmpimage103 audit PRESENT 20400 logs 7 scratch ABSENT;
photorec14 audit PRESENT 13944 logs 5 scratch ABSENT;
push182 audit PRESENT 4084 logs 2 scratch ABSENT;
assets102 audit PRESENT 23110 logs 8 scratch ABSENT.
ACTIVE_NAMES phase-assets103 phase-health113 phase-hangsynth81 phase-phoneready16 phase-push183 phase-release85 phase-status90 phase-tmpimage104.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
2 of 7 briefed excl. own (status90 no dir at snapshot;
release85 no dir at snapshot (gone vs TMPIMAGE103);
hangsynth81 no dir at snapshot;
health113 951 ACTIVE briefed;
assets103 2907 ACTIVE briefed;
phoneready16 no dir at snapshot;
push183 no dir at snapshot (audit ABSENT, scratch ABSENT)).
Own `phase-tmpimage104` excluded from counts.
Churn TMPIMAGE103 probe (05:25:31) -> this probe scan (05:26:48):
`phase-hangsynth80` 49391 B, `phase-health112` 4131 B,
`phase-photorec14` 0 B, `phase-release85` 0 B,
`phase-status89` 0 B dirs gone;
new `phase-health113` 951 B; guard trio + ipa + muperfect unchanged;
`phase-assets103` still present 2907 B (dir mtime advanced
2026-12-12T05:24:59+02:00 -> 2026-12-12T05:26:10+02:00).
Churn volatile during census minutes — snapshot only.
Endprobe churn 05:26:48 -> 05:26:55: `phase-assets103` gone,
`phase-status90` new (2026-12-12T05:26:53+02:00);
same 27 dirs excl. own at endprobe (listdir only, -1 +1).

Disk watch: census-live DF_FREE_LIVE 8198754304 at probe
(census log). TMPIMAGE103 probe token 8207339520, TMPIMAGE102 probe token 8211337216, TMPIMAGE101 probe token 8217399296, TMPIMAGE100 probe token 8227926016, TMPIMAGE99 probe token 8243363840, TMPIMAGE98 probe token 8242954240, TMPIMAGE97 probe token 8245940224, TMPIMAGE96 probe token 8254791680, TMPIMAGE95 probe token 8260595712, TMPIMAGE94 probe token 8264593408, TMPIMAGE93 probe token 8272564224, TMPIMAGE92 probe token 8273416192 carried here in arithmetic.
Arithmetic: 8198754304-8207339520=-8585216
Arithmetic: 8198754304-8211337216=-12582912
Arithmetic: 8198754304-8217399296=-18644992
Arithmetic: 8198754304-8227926016=-29171712
Arithmetic: 8198754304-8243363840=-44609536
Arithmetic: 8198754304-8242954240=-44199936
Arithmetic: 8198754304-8245940224=-47185920
Arithmetic: 8198754304-8254791680=-56037376
Arithmetic: 8198754304-8260595712=-61841408
Arithmetic: 8198754304-8264593408=-65839104
Arithmetic: 8198754304-8272564224=-73809920
Arithmetic: 8198754304-8273416192=-74661888
Live free below TMPIMAGE103 probe by 8585216 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8198754304 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 27
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 21
- NONZERO_TOTAL_BYTES_DEPTH2 7618998
- NONZERO_TOTAL_BYTES_DU 1366766022
- ALL_PHASE_DU_TOTAL 1367088853
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8198754304

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-103 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (21; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage104` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status90/release85/hangsynth81/health113/assets103/phoneready16/push183 + own — present as dir at snapshot: health113 951, assets103 2907);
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
not briefed ACTIVE this lane; hangsynth80/health112/photorec14/release85/status89 dirs gone vs TMPIMAGE103, health113 new).

## Delta vs TMPIMAGE103

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE103:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE103 snapshot: `tmp/phase-hangsynth80` 49391,
`tmp/phase-health112` 4131, `tmp/phase-photorec14` 0,
`tmp/phase-release85` 0, `tmp/phase-status89` 0.
New at census snapshot: `phase-health113` 951.
Phase dirs excl. own 31 -> 27 (-4; -5 gone +1 new = -4).
Depth≤2 nonzero total 7671569 -> 7618998 (-52571; new +951,
gone hangsynth80/health112/photorec14/release85/status89 -53522,
net -52571).
Arithmetic: 49391+4131+0+0+0=53522
Arithmetic: 53522-951=52571
Arithmetic: 7618998-7671569=-52571
Arithmetic: 1366766022-1366818593=-52571
Arithmetic: 1367088853-1367141424=-52571
Arithmetic: 27-31=-4
Arithmetic: 6-7=-1
Arithmetic: 21-24=-3
Arithmetic: 2907+951+11997+1668659+117808+5816676=7618998
Arithmetic: 2907+951+430722241+929689528+117808+6232587=1366766022
Arithmetic: 1366766022+322831=1367088853
DU nonzero total 1366818593 -> 1366766022 (-52571). All-phase du
total 1367141424 -> 1367088853 (-52571). Zero count 24 -> 21
(depth≤2; gone zero photorec14/release85/status89, gone nonzero hangsynth80/health112, new nonzero health113).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:26:48. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets103 | 2907 | 2907 | 1 | 2026-12-12T05:26:10+02:00 | 2026-12-12T05:26:10+02:00 | ACTIVE briefed |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.501h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.997h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health113 | 951 | 951 | 1 | 2026-12-12T05:26:44+02:00 | 2026-12-12T05:26:44+02:00 | ACTIVE briefed |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.734h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.001h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs: tmp/phase-status90, tmp/phase-release85, tmp/phase-hangsynth81, tmp/phase-phoneready16, tmp/phase-push183 no dir at snapshot scan.
ASSETS103 sibling audit PRESENT at probe (20588 B, scratch PRESENT, logs 5); snapshot taken at probe, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 27 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 21 depth≤2; briefed-ACTIVE dirs present
2 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7618998 B; nonzero `du -sb` total
1366766022 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367088853 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.734h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.499h old); touch newest 2026-12-11T19:50:13+02:00 (9.610h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:26:48+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE103/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:26:48 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE103 tokens
(untouched vs TMPIMAGE103); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.997 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.501 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.001 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:26:48+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.997h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.501h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.001h). Live depth≤2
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
status90/release85/hangsynth81/health113/assets103/phoneready16/push183/tmpimage104 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE103 hours 15.018/16.522/15.022 at
its probe, TMPIMAGE102 hours 15.045/16.549/15.049 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage104.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 27, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 21 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7618998,
NONZERO_TOTAL_BYTES_DU 1366766022, ALL_PHASE_DU_TOTAL 1367088853,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.997/16.501/15.001,
prior 15.018/16.522/15.022,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status90
tmp/phase-release85 tmp/phase-hangsynth81
tmp/phase-health113 tmp/phase-assets103
tmp/phase-phoneready16 tmp/phase-push183
tmp/phase-tmpimage104 tmp/phase-tmpimage103
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-hangsynth80 tmp/phase-health112
tmp/stockxbl/xbl.elf,
delta arithmetic 7618998-7671569=-52571,
1366766022-1366818593=-52571, 1367088853-1367141424=-52571,
27-31=-4, 6-7=-1, 21-24=-3,
49391+4131+0+0+0=53522, 53522-951=52571,
8198754304, 8207339520, 8211337216, 8217399296, 8227926016, 8243363840, 8242954240, 8245940224, 8254791680, 8260595712, 8264593408, 8272564224, 8273416192,
29693, 20588, 9501, 39335, 29088, 16129, 20400, 13944, 23110, 951, 49391, 4131, 53522, 52571, 9.734, 9.610, 7.499,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage104-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage104/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage104-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage104-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage104-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage104-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage104.py`,
`logs/phase-tmpimage104-*.log`.
