# TMPIMAGE187 audit — `tmp/phase-*` census #187 (REPORT ONLY)

Lane TMPIMAGE187. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage187/` (census script, removed
at end, verified absent; project scratch ABSENT at probe and
endprobe snapshots below — own scratch is this census dir itself).
Logs: `logs/phase-tmpimage187-*.log`.
Harness: `scripts/test-tmpimage187.py`.

Sources read: `TMPIMAGE186-AUDIT.md` (31 dirs excl. own, 6 nonzero
7619986 B depth≤2 / 1366767010 B du, 25 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 12.606h /
drivers2 14.110h / pack10 12.610h remaining then at
2026-12-12T07:50:15+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS179-AUDIT.md` sibling
snapshot-or-absent (ABSENT at lane-start read attempt
2026-12-12T07:51:50+02:00, PRESENT 19017 B at probe and at
endprobe this lane, logs 9, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage187-census.log` (probe
2026-12-12T07:52:42+02:00, cutoff 2026-12-11T07:52:42+02:00;
end listdir re-check in same log 2026-12-12T07:52:43+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status145 audit ABSENT logs 1 scratch PRESENT;
release156 audit PRESENT 29261 logs 1 scratch PRESENT;
hangsynth132 audit ABSENT logs 6 scratch ABSENT;
health173 audit PRESENT 21511 logs 20 scratch ABSENT;
assets179 audit PRESENT 19017 logs 9 scratch ABSENT;
phoneready31 audit PRESENT 10336 logs 7 scratch ABSENT;
push237 audit PRESENT 4273 logs 3 scratch ABSENT;
tmpimage187 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status145 phase-release156 phase-hangsynth132 phase-health173 phase-assets179 phase-phoneready31 phase-push237 phase-tmpimage187.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
2 of 7 briefed slots excl. own (status145/release156 present; hangsynth132/health173/assets179/phoneready31/push237 no dir at snapshot).
Own `phase-tmpimage187` excluded from counts.
Churn TMPIMAGE186 probe (07:50:15) -> this probe scan (07:52:42):
`phase-assets178`, `phase-hangsynth132`, `phase-health173`, `phase-push237`, `phase-status144` dirs gone vs TMPIMAGE186 census;
`phase-hangsynth133`, `phase-release156`, `phase-status145` dirs new at census snapshot vs TMPIMAGE186 census;
guard trio + ipa + muperfect unchanged;
ASSETS179 audit ABSENT at lane-start read, PRESENT at probe (19017 B, logs 9, scratch ABSENT) and at endprobe (same; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:52:42 -> 07:52:43: dir list unchanged (29 -> 29 excl. own, listdir only, no new/gone);
sibling snapshots probe vs endprobe identical (SIBLING_IDENTICAL True in census log).

Disk watch: census-live DF_FREE_LIVE 7719309312 at probe
(census log). TMPIMAGE186 probe token 7721402368, TMPIMAGE185 probe token 7729848320, TMPIMAGE184 probe token 7729963008, TMPIMAGE183 probe token 7738093568, TMPIMAGE182 probe token 7739711488, TMPIMAGE181 probe token 7757783040, TMPIMAGE180 probe token 7763193856 carried here in arithmetic.
Arithmetic: 7719309312-7721402368=-2093056
Arithmetic: 7719309312-7729848320=-10539008
Arithmetic: 7719309312-7729963008=-10653696
Arithmetic: 7719309312-7738093568=-18784256
Arithmetic: 7719309312-7739711488=-20402176
Arithmetic: 7719309312-7763193856=-43884544
Arithmetic: 7719309312-7757783040=-38473728
Live free vs TMPIMAGE186 probe by -2093056 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7719309312 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7621208
- NONZERO_TOTAL_BYTES_DU 1366768232
- ALL_PHASE_DU_TOTAL 1367091063
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7719309312

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-186 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2, and briefed-ACTIVE zero dir release156).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage187` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status145/release156/hangsynth132/health173/assets179/phoneready31/push237 + own — status145/release156 present, hangsynth132/health173/assets179/phoneready31/push237 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-hangsynth133).

## Delta vs TMPIMAGE186

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE186:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE186 census scan: `phase-assets178`, `phase-hangsynth132`, `phase-health173`, `phase-push237`, `phase-status144`.
New at census snapshot scan: `phase-hangsynth133`, `phase-release156`, `phase-status145`.
Changed continuing: none of the continuing nonzero dirs changed size (guard/ipa/muperfect delta 0).
Phase dirs excl. own 31 -> 29 (-2; +3 new (hangsynth133, release156, status145) -5 gone (assets178, hangsynth132, health173, push237, status144) = -2; scan snapshot 29, endprobe 29).
Depth≤2 nonzero total 7619986 -> 7621208 (+1222; gone nonzero -4846 (phase-assets178 2915, phase-hangsynth132 1931),
new nonzero +6068 (2107 (phase-hangsynth133), 3961 (phase-status145)),
new zero +1 dir (phase-release156),
changed continuing +0,
gone zero -3 dirs (phase-health173, phase-push237, phase-status144),
guard/ipa/muperfect delta 0,
net +1222).
Arithmetic: 7621208-7619986=1222
Arithmetic: 1366768232-1366767010=1222
Arithmetic: 1367091063-1367089841=1222
Arithmetic: 29-31=-2
Arithmetic: 6-6=0
Arithmetic: 23-25=-2
Arithmetic: 7621208-1222=7619986
Arithmetic: 2915+1931=4846
Arithmetic: 2107+3961=6068
Arithmetic: -4846+6068=1222
Arithmetic: 1668659+11997+5816676+117808+2107+3961=7621208
Arithmetic: 929689528+430722241+6232587+117808+2107+3961=1366768232
Arithmetic: 1366768232+322831=1367091063
DU nonzero total 1366767010 -> 1366768232 (+1222). All-phase du
total 1367089841 -> 1367091063 (+1222). Zero count 25 -> 23
(depth≤2; gone zero health173/push237/status144, gone nonzero assets178/hangsynth132, new nonzero hangsynth133/status145, new zero release156).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS179 audit ABSENT at lane-start read, PRESENT at probe and at endprobe, scratch ABSENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:52:42. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.610h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.678h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.979h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.227h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.915h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.069h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.565h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.885h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.885h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.884h) |
| tmp/phase-hangsynth133 | 2107 | 2107 | 1 | 2026-12-12T07:52:42+02:00 | 2026-12-12T07:52:42+02:00 | ACTIVE-UNKNOWN (<24h, 0.000h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.884h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.165h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.878h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.879h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.877h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.569h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.531h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.429h) |
| tmp/phase-release156 | 0 | 0 | 0 | 2026-12-12T07:52:08+02:00 | 2026-12-12T07:52:08+02:00 | ACTIVE briefed zero depth≤2 (<24h, 0.009h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.830h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.829h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.829h) |
| tmp/phase-status145 | 3961 | 3961 | 1 | 2026-12-12T07:52:05+02:00 | 2026-12-12T07:52:05+02:00 | ACTIVE briefed (<24h, 0.010h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.829h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.041h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.429h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.529h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.839h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth132 tmp/phase-health173 tmp/phase-assets179 tmp/phase-phoneready31 tmp/phase-push237 no dir at snapshot scan.
Endprobe churn: +0 29 -> 29 excl. own (listdir only, no new/gone); sibling snapshots probe vs endprobe identical.
ASSETS179 sibling audit ABSENT at lane-start read, PRESENT at probe and at endprobe (19017 B, logs 9, scratch ABSENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
2 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7621208 B; nonzero `du -sb` total
1366768232 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367091063 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.788h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.165h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.931h old); touch newest 2026-12-11T19:50:13+02:00 (12.041h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:52:42+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE186/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:52:42+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE186 tokens
(untouched vs TMPIMAGE186); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.565 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.069 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.569 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:52:42+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.565h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.069h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.569h remaining). Live depth≤2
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
status145/release156/hangsynth132/health173/assets179/phoneready31/push237/tmpimage187 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
checkfix 20:39:06, winhostspec 21:20:57, drivers2 guard 21:56:52) —
re-census then. Prior TMPIMAGE186 hours 12.606/14.110/12.610 at its probe, TMPIMAGE185 hours 12.631/14.135/12.635, TMPIMAGE184 hours 12.668/14.172/12.672, TMPIMAGE183 hours 12.696/14.200/12.700 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage187.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7621208,
NONZERO_TOTAL_BYTES_DU 1366768232, ALL_PHASE_DU_TOTAL 1367091063,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.565/14.069/12.569,
prior 12.606/14.110/12.610,
prior 12.631/14.135/12.635,
prior 12.668/14.172/12.672,
prior 12.696/14.200/12.700,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status145
tmp/phase-release156 tmp/phase-hangsynth132
tmp/phase-health173 tmp/phase-assets179
tmp/phase-phoneready31 tmp/phase-push237
tmp/phase-tmpimage187
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets178
tmp/phase-hangsynth133 tmp/phase-status144
tmp/phase-release155 tmp/phase-status143
tmp/phase-photorec29
tmp/stockxbl/xbl.elf,
delta arithmetic 7621208-7619986=1222,
1366768232-1366767010=1222, 1367091063-1367089841=1222,
29-31=-2, 6-6=0, 23-25=-2,
7719309312, 7721402368, 7729848320, 7729963008, 7738093568, 7739711488, 7757783040, 7763193856,
1222, -2093056,
12.788, 12.165, 12.041, 9.931,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage187-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage187/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage187-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage187-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage187-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage187-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage187.py`,
`logs/phase-tmpimage187-*.log`.
