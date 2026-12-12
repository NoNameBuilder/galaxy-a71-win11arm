# TMPIMAGE185 audit — `tmp/phase-*` census #185 (REPORT ONLY)

Lane TMPIMAGE185. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage185/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage185-*.log`.
Harness: `scripts/test-tmpimage185.py`.

Sources read: `TMPIMAGE184-AUDIT.md` (31 dirs excl. own, 7 nonzero
7679611 B depth≤2 / 1366826635 B du, 24 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 12.668h /
drivers2 14.172h / pack10 12.672h remaining then at
2026-12-12T07:46:32+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS177-AUDIT.md` sibling
snapshot-or-absent (ABSENT at lane-start read attempt,
ABSENT at probe and at endprobe this lane, logs 3, scratch PRESENT;
see below).
Primary evidence: `logs/phase-tmpimage185-census.log` (probe
2026-12-12T07:48:45+02:00, cutoff 2026-12-11T07:48:45+02:00;
end listdir re-check in same log 2026-12-12T07:48:45+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status143 audit PRESENT 51092 logs 2 scratch ABSENT;
release154 audit PRESENT 29269 logs 0 scratch ABSENT;
hangsynth131 audit ABSENT logs 0 scratch PRESENT;
health172 audit PRESENT 20103 logs 17 scratch PRESENT;
assets177 audit ABSENT logs 3 scratch PRESENT;
devsess31 audit PRESENT 19202 logs 7 scratch ABSENT;
push236 audit ABSENT logs 0 scratch ABSENT;
tmpimage185 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status143 phase-release154 phase-hangsynth131 phase-health172 phase-assets177 phase-devsess31 phase-push236 phase-tmpimage185.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (hangsynth131/health172/assets177 present; status143/release154/devsess31/push236 no dir at snapshot).
Own `phase-tmpimage185` excluded from counts.
Churn TMPIMAGE184 probe (07:46:32) -> this probe scan (07:48:45):
`phase-assets176`, `phase-hangsynth130`, `phase-health171`, `phase-release153`, `phase-status143` dirs gone vs TMPIMAGE184 census;
`phase-assets177`, `phase-hangsynth131`, `phase-health172`, `phase-photorec29` dirs new at census snapshot vs TMPIMAGE184 census;
guard trio + ipa + muperfect unchanged;
ASSETS177 audit ABSENT at lane-start read, at probe (logs 3, scratch PRESENT) and at endprobe (same; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:48:45 -> 07:48:45: dir list unchanged (30 -> 30 excl. own, listdir only, no new/gone);
sibling snapshots probe vs endprobe differ only status143 logs 2 -> 3 (SIBLING_IDENTICAL False).

Disk watch: census-live DF_FREE_LIVE 7729848320 at probe
(census log). TMPIMAGE184 probe token 7729963008, TMPIMAGE183 probe token 7738093568, TMPIMAGE182 probe token 7739711488, TMPIMAGE181 probe token 7757783040, TMPIMAGE180 probe token 7763193856 carried here in arithmetic.
Arithmetic: 7729848320-7729963008=-114688
Arithmetic: 7729848320-7738093568=-8245248
Arithmetic: 7729848320-7739711488=-9863168
Arithmetic: 7729848320-7763193856=-33345536
Arithmetic: 7729848320-7757783040=-27934720
Live free vs TMPIMAGE184 probe by -114688 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7729848320 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7622319
- NONZERO_TOTAL_BYTES_DU 1366769343
- ALL_PHASE_DU_TOTAL 1367092174
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7729848320

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-184 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2, and briefed-ACTIVE zero dir hangsynth131).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage185` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status143/release154/hangsynth131/health172/assets177/devsess31/push236 + own — hangsynth131/health172/assets177 present, status143/release154/devsess31/push236 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-photorec29).

## Delta vs TMPIMAGE184

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE184:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE184 census scan: `phase-assets176`, `phase-hangsynth130`, `phase-health171`, `phase-release153`, `phase-status143`.
New at census snapshot scan: `phase-assets177`, `phase-hangsynth131`, `phase-health172`, `phase-photorec29`.
Changed continuing: none of the continuing nonzero dirs changed size (guard/ipa/muperfect delta 0).
Phase dirs excl. own 31 -> 30 (-1; +4 new (assets177, hangsynth131, health172, photorec29) -5 gone (assets176, hangsynth130, health171, release153, status143) = -1; scan snapshot 30, endprobe 30).
Depth≤2 nonzero total 7679611 -> 7622319 (-57292; gone nonzero -64471 (phase-assets176 3233, phase-hangsynth130 57890, phase-health171 3348),
new nonzero +7179 (2846 (phase-assets177), 1849 (phase-health172), 2484 (phase-photorec29)),
new zero +1 dir (phase-hangsynth131),
changed continuing +0,
gone zero -2 dirs (phase-release153, phase-status143),
guard/ipa/muperfect delta 0,
net -57292).
Arithmetic: 7622319-7679611=-57292
Arithmetic: 1366769343-1366826635=-57292
Arithmetic: 1367092174-1367149466=-57292
Arithmetic: 30-31=-1
Arithmetic: 7-7=0
Arithmetic: 23-24=-1
Arithmetic: 7622319+57292=7679611
Arithmetic: 3233+57890+3348=64471
Arithmetic: 2846+1849+2484=7179
Arithmetic: -64471+7179=-57292
Arithmetic: 1668659+11997+5816676+117808+2846+1849+2484=7622319
Arithmetic: 929689528+430722241+6232587+117808+2846+1849+2484=1366769343
Arithmetic: 1366769343+322831=1367092174
DU nonzero total 1366826635 -> 1366769343 (-57292). All-phase du
total 1367149466 -> 1367092174 (-57292). Zero count 24 -> 23
(depth≤2; gone zero release153/status143, gone nonzero assets176/hangsynth130/health171, new nonzero assets177/health172/photorec29, new zero hangsynth131).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS177 audit ABSENT at lane-start read, at probe and at endprobe, scratch PRESENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:48:45. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.544h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.612h) |
| tmp/phase-assets177 | 2846 | 2846 | 1 | 2026-12-12T07:48:07+02:00 | 2026-12-12T07:48:07+02:00 | ACTIVE briefed (<24h, 0.010h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.913h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.161h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.849h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.135h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.631h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.819h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.819h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.818h) |
| tmp/phase-hangsynth131 | 0 | 0 | 0 | 2026-12-12T07:47:11+02:00 | 2026-12-12T07:47:11+02:00 | ACTIVE briefed zero depth≤2 (<24h, 0.026h) |
| tmp/phase-health172 | 1849 | 1849 | 1 | 2026-12-12T07:47:49+02:00 | 2026-12-12T07:47:52+02:00 | ACTIVE briefed (<24h, 0.014h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.818h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.099h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.812h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.813h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.812h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.635h remaining) |
| tmp/phase-photorec29 | 2484 | 2484 | 1 | 2026-12-12T07:48:10+02:00 | 2026-12-12T07:48:10+02:00 | ACTIVE-UNKNOWN (<24h, 0.010h) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.465h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.363h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.764h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.764h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.763h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.763h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.976h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.363h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.463h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.773h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status143 tmp/phase-release154 tmp/phase-devsess31 tmp/phase-push236 no dir at snapshot scan.
Endprobe churn: +0 30 -> 30 excl. own (listdir only, no new/gone); sibling snapshots probe vs endprobe differ only status143 logs 2 -> 3.
ASSETS177 sibling audit ABSENT at lane-start read, at probe and at endprobe (logs 3, scratch PRESENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7622319 B; nonzero `du -sb` total
1366769343 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367092174 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.722h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.099h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.865h old); touch newest 2026-12-11T19:50:13+02:00 (11.976h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:48:45+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE184/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:48:45+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE184 tokens
(untouched vs TMPIMAGE184); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.631 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.135 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.635 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:48:45+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.631h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.135h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.635h remaining). Live depth≤2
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
status143/release154/hangsynth131/health172/assets177/devsess31/push236/tmpimage185 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
checkfix 20:39:06, winhostspec 21:20:57, drivers2 guard 21:56:52) —
re-census then. Prior TMPIMAGE184 hours 12.668/14.172/12.672 at its probe, TMPIMAGE183 hours 12.696/14.200/12.700, TMPIMAGE182 hours 12.730/14.234/12.734 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage185.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7622319,
NONZERO_TOTAL_BYTES_DU 1366769343, ALL_PHASE_DU_TOTAL 1367092174,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.631/14.135/12.635,
prior 12.668/14.172/12.672,
prior 12.696/14.200/12.700,
prior 12.730/14.234/12.734,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status143
tmp/phase-release154 tmp/phase-hangsynth131
tmp/phase-health172 tmp/phase-assets177
tmp/phase-devsess31 tmp/phase-push236
tmp/phase-tmpimage185
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets176
tmp/phase-hangsynth130 tmp/phase-health171
tmp/phase-release153 tmp/phase-status143
tmp/phase-photorec29
tmp/stockxbl/xbl.elf,
delta arithmetic 7622319-7679611=-57292,
1366769343-1366826635=-57292, 1367092174-1367149466=-57292,
30-31=-1, 7-7=0, 23-24=-1,
7729848320, 7729963008, 7738093568, 7739711488, 7757783040, 7763193856,
-57292, -114688,
12.722, 12.099, 11.976, 9.865,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage185-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage185/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage185-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage185-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage185-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage185-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage185.py`,
`logs/phase-tmpimage185-*.log`.
