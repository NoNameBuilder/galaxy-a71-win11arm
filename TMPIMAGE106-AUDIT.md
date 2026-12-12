# TMPIMAGE106 audit — `tmp/phase-*` census #106 (REPORT ONLY)

Lane TMPIMAGE106. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage106/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage106-*.log`.
Harness: `scripts/test-tmpimage106.py`.

Sources read: `TMPIMAGE105-AUDIT.md` (28 dirs excl. own, 6 nonzero
7684755 B depth≤2 / 1366831779 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.974h /
drivers2 16.478h / pack10 14.978h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS105` sibling snapshot-or-absent
(ABSENT at census probe below, logs 3, scratch PRESENT).
Primary evidence: `logs/phase-tmpimage106-census.log` (probe
2026-12-12T05:29:59+02:00, cutoff 2026-12-11T05:29:59+02:00);
end listdir re-check `logs/phase-tmpimage106-endprobe.log`
(2026-12-12T05:30:06+02:00, names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status91 audit PRESENT 41457 logs 1 scratch PRESENT;
release87 audit PRESENT 28775 logs 1 scratch PRESENT;
hangsynth82 audit ABSENT logs 1 scratch PRESENT;
health115 audit PRESENT 15725 logs 19 scratch ABSENT;
assets105 audit ABSENT logs 3 scratch PRESENT;
stocksess16 audit PRESENT 12951 logs 1 scratch ABSENT;
push184 audit PRESENT 4131 logs 2 scratch ABSENT;
tmpimage106 audit ABSENT logs 1 scratch PRESENT;
status90 audit PRESENT 37748 logs 5 scratch ABSENT;
release86 audit PRESENT 29186 logs 6 scratch ABSENT;
hangsynth81 audit ABSENT logs 6 scratch ABSENT;
health114 audit PRESENT 16058 logs 19 scratch ABSENT;
assets104 audit PRESENT 21771 logs 8 scratch ABSENT;
stockready15 audit PRESENT 9932 logs 5 scratch ABSENT;
tmpimage105 audit PRESENT 20330 logs 7 scratch ABSENT.
ACTIVE_NAMES phase-assets105 phase-hangsynth82 phase-release87 phase-status91 phase-tmpimage106.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed excl. own (status91 6165 ACTIVE briefed;
release87 0 ACTIVE briefed ZERO depth≤2;
hangsynth82 2448 ACTIVE briefed;
health115 no dir at snapshot;
assets105 2495 ACTIVE briefed;
stocksess16 no dir at snapshot;
push184 no dir at snapshot).
Own `phase-tmpimage106` excluded from counts.
Churn TMPIMAGE105 probe (05:28:11) -> this probe scan (05:29:59):
`phase-assets104` 3024 B, `phase-hangsynth81` 66591 B,
`phase-health114` 0 B dirs gone vs TMPIMAGE105 census
(health114 already gone at TMPIMAGE105 endprobe);
new `phase-assets105` 2495 B, `phase-hangsynth82` 2448 B,
`phase-release87` 0 B, `phase-status91` 6165 B (status91 was
TMPIMAGE105 endprobe-new, not in its census snapshot);
guard trio + ipa + muperfect unchanged;
ASSETS105 audit ABSENT at probe (sibling in flight).
Churn volatile during census minutes — snapshot only.
Endprobe churn 05:29:59 -> 05:30:06: `phase-release87` gone;
28 dirs excl. own at endprobe (listdir only, -1 +0 vs census).

Disk watch: census-live DF_FREE_LIVE 8195440640 at probe
(census log). TMPIMAGE105 probe token 8203653120, TMPIMAGE104 probe token 8198754304, TMPIMAGE103 probe token 8207339520, TMPIMAGE102 probe token 8211337216, TMPIMAGE101 probe token 8217399296, TMPIMAGE100 probe token 8227926016, TMPIMAGE99 probe token 8243363840, TMPIMAGE98 probe token 8242954240, TMPIMAGE97 probe token 8245940224, TMPIMAGE96 probe token 8254791680, TMPIMAGE95 probe token 8260595712, TMPIMAGE94 probe token 8264593408, TMPIMAGE93 probe token 8272564224, TMPIMAGE92 probe token 8273416192 carried here in arithmetic.
Arithmetic: 8195440640-8203653120=-8212480
Arithmetic: 8195440640-8198754304=-3313664
Arithmetic: 8195440640-8207339520=-11898880
Arithmetic: 8195440640-8211337216=-15896576
Arithmetic: 8195440640-8217399296=-21958656
Arithmetic: 8195440640-8227926016=-32485376
Arithmetic: 8195440640-8243363840=-47923200
Arithmetic: 8195440640-8242954240=-47513600
Arithmetic: 8195440640-8245940224=-50499584
Arithmetic: 8195440640-8254791680=-59351040
Arithmetic: 8195440640-8260595712=-65155072
Arithmetic: 8195440640-8264593408=-69152768
Arithmetic: 8195440640-8272564224=-77123584
Arithmetic: 8195440640-8273416192=-77975552
Live free below TMPIMAGE105 probe by 8212480 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8195440640 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7626248
- NONZERO_TOTAL_BYTES_DU 1366773272
- ALL_PHASE_DU_TOTAL 1367096103
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8195440640

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-105 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage106` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status91/release87/hangsynth82/health115/assets105/stocksess16/push184 + own — present as dir at snapshot: status91 6165, release87 0, hangsynth82 2448, assets105 2495);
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
not briefed ACTIVE this lane; assets104/hangsynth81/health114 dirs gone vs TMPIMAGE105 census, assets105/hangsynth82/release87/status91 new vs that census).

## Delta vs TMPIMAGE105

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE105:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE105 census snapshot: `tmp/phase-assets104` 3024,
`tmp/phase-hangsynth81` 66591, `tmp/phase-health114` 0.
New at census snapshot: `phase-assets105` 2495, `phase-hangsynth82` 2448, `phase-release87` 0, `phase-status91` 6165.
Phase dirs excl. own 28 -> 29 (+1; -3 gone +4 new = +1).
Depth≤2 nonzero total 7684755 -> 7626248 (-58507; new +11108,
gone assets104/hangsynth81/health114 -69615,
net -58507).
Arithmetic: 2495+2448+0+6165=11108
Arithmetic: 3024+66591+0=69615
Arithmetic: 11108-69615=-58507
Arithmetic: 7626248-7684755=-58507
Arithmetic: 1366773272-1366831779=-58507
Arithmetic: 1367096103-1367154610=-58507
Arithmetic: 29-28=1
Arithmetic: 7-6=1
Arithmetic: 22-22=0
Arithmetic: 2495+2448+6165+11997+1668659+117808+5816676=7626248
Arithmetic: 2495+2448+430722241+929689528+117808+6232587+6165=1366773272
Arithmetic: 1366773272+322831=1367096103
DU nonzero total 1366831779 -> 1366773272 (-58507). All-phase du
total 1367154610 -> 1367096103 (-58507). Zero count 22 -> 22
(depth≤2; gone zero health114, new zero release87, other zero unchanged).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:29:59. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets105 | 2495 | 2495 | 1 | 2026-12-12T05:29:45+02:00 | 2026-12-12T05:29:45+02:00 | ACTIVE briefed |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.448h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.944h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth82 | 2448 | 2448 | 1 | 2026-12-12T05:29:30+02:00 | 2026-12-12T05:29:30+02:00 | ACTIVE briefed |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.787h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.948h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-release87 | 0 | 0 | 0 | 2026-12-12T05:28:53+02:00 | 2026-12-12T05:28:53+02:00 | ACTIVE briefed (ZERO depth≤2; gone at endprobe) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status91 | 6165 | 6165 | 1 | 2026-12-12T05:28:47+02:00 | 2026-12-12T05:28:47+02:00 | ACTIVE briefed |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs: tmp/phase-health115, tmp/phase-stocksess16, tmp/phase-push184 no dir at snapshot scan.
Endprobe churn: tmp/phase-release87 gone after census snapshot (not removed here; sibling lane cleaned).
ASSETS105 sibling audit ABSENT at probe (logs 3, scratch PRESENT); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
4 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7626248 B; nonzero `du -sb` total
1366773272 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367096103 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.787h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.552h old); touch newest 2026-12-11T19:50:13+02:00 (9.663h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:29:59+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE105/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:29:59 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE105 tokens
(untouched vs TMPIMAGE105); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.944 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.448 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.948 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:29:59+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.944h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.448h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.948h). Live depth≤2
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
status91/release87/hangsynth82/health115/assets105/stocksess16/push184/tmpimage106/status90 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE105 hours 14.974/16.478/14.978 at
its probe, TMPIMAGE104 hours 14.997/16.501/15.001 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage106.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7626248,
NONZERO_TOTAL_BYTES_DU 1366773272, ALL_PHASE_DU_TOTAL 1367096103,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.944/16.448/14.948,
prior 14.974/16.478/14.978,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status91
tmp/phase-release87 tmp/phase-hangsynth82
tmp/phase-health115 tmp/phase-assets105
tmp/phase-stocksess16 tmp/phase-push184
tmp/phase-tmpimage106 tmp/phase-tmpimage105
tmp/phase-status90 tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets104 tmp/phase-hangsynth81 tmp/phase-health114
tmp/stockxbl/xbl.elf,
delta arithmetic 7626248-7684755=-58507,
1366773272-1366831779=-58507, 1367096103-1367154610=-58507,
29-28=1, 7-6=1, 22-22=0,
2495+2448+0+6165=11108, 3024+66591+0=69615, 11108-69615=-58507,
8195440640, 8203653120, 8198754304, 8207339520, 8211337216, 8217399296, 8227926016, 8243363840, 8242954240, 8245940224, 8254791680, 8260595712, 8264593408, 8272564224, 8273416192,
41457, 28775, 15725, 12951, 4131, 37748, 29186, 16058, 21771, 9932, 20330, 2495, 2448, 6165, 3024, 66591, 11108, 69615, -58507, 9.787, 9.663, 7.552,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage106-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage106/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage106-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage106-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage106-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage106-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage106.py`,
`logs/phase-tmpimage106-*.log`.
