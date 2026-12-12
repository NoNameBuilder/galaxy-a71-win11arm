# TMPIMAGE186 audit — `tmp/phase-*` census #186 (REPORT ONLY)

Lane TMPIMAGE186. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage186/` (census script, removed
at end, verified absent; project scratch ABSENT at probe and
endprobe snapshots below). Logs: `logs/phase-tmpimage186-*.log`.
Harness: `scripts/test-tmpimage186.py`.

Sources read: `TMPIMAGE185-AUDIT.md` (30 dirs excl. own, 7 nonzero
7622319 B depth≤2 / 1366769343 B du, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 12.631h /
drivers2 14.135h / pack10 12.635h remaining then at
2026-12-12T07:48:45+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS178-AUDIT.md` sibling
snapshot-or-absent (ABSENT at lane-start read attempt
2026-12-12T07:50:04+02:00, PRESENT 19340 B at probe and at
endprobe this lane, logs 3, scratch PRESENT; see below).
Primary evidence: `logs/phase-tmpimage186-census.log` (probe
2026-12-12T07:50:15+02:00, cutoff 2026-12-11T07:50:15+02:00;
end listdir re-check in same log 2026-12-12T07:50:16+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status144 audit ABSENT logs 0 scratch PRESENT;
release155 audit PRESENT 29002 logs 0 scratch ABSENT;
hangsynth132 audit ABSENT logs 1 scratch PRESENT;
health173 audit ABSENT logs 2 scratch PRESENT;
assets178 audit PRESENT 19340 logs 3 scratch PRESENT;
phoneready31 audit PRESENT 10336 logs 0 scratch ABSENT;
push237 audit ABSENT logs 0 scratch PRESENT;
tmpimage186 audit ABSENT logs 0 scratch ABSENT.
ACTIVE_NAMES phase-status144 phase-release155 phase-hangsynth132 phase-health173 phase-assets178 phase-phoneready31 phase-push237 phase-tmpimage186.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
5 of 7 briefed slots excl. own (status144/hangsynth132/health173/assets178/push237 present; release155/phoneready31 no dir at snapshot).
Own `phase-tmpimage186` excluded from counts.
Churn TMPIMAGE185 probe (07:48:45) -> this probe scan (07:50:15):
`phase-assets177`, `phase-hangsynth131`, `phase-health172`, `phase-photorec29` dirs gone vs TMPIMAGE185 census;
`phase-assets178`, `phase-hangsynth132`, `phase-health173`, `phase-push237`, `phase-status144` dirs new at census snapshot vs TMPIMAGE185 census;
guard trio + ipa + muperfect unchanged;
ASSETS178 audit ABSENT at lane-start read, PRESENT at probe (19340 B, logs 3, scratch PRESENT) and at endprobe (same; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:50:15 -> 07:50:16: dir list unchanged (31 -> 31 excl. own, listdir only, no new/gone);
sibling snapshots probe vs endprobe substantively identical (no field diffs).

Disk watch: census-live DF_FREE_LIVE 7721402368 at probe
(census log). TMPIMAGE185 probe token 7729848320, TMPIMAGE184 probe token 7729963008, TMPIMAGE183 probe token 7738093568, TMPIMAGE182 probe token 7739711488, TMPIMAGE181 probe token 7757783040, TMPIMAGE180 probe token 7763193856 carried here in arithmetic.
Arithmetic: 7721402368-7729848320=-8445952
Arithmetic: 7721402368-7729963008=-8560640
Arithmetic: 7721402368-7738093568=-16691200
Arithmetic: 7721402368-7739711488=-18309120
Arithmetic: 7721402368-7763193856=-41791488
Arithmetic: 7721402368-7757783040=-36380672
Live free vs TMPIMAGE185 probe by -8445952 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7721402368 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7619986
- NONZERO_TOTAL_BYTES_DU 1366767010
- ALL_PHASE_DU_TOTAL 1367089841
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7721402368

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-185 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2, and briefed-ACTIVE zero dirs health173/push237/status144).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage186` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status144/release155/hangsynth132/health173/assets178/phoneready31/push237 + own — status144/hangsynth132/health173/assets178/push237 present, release155/phoneready31 no dir at snapshot);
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

## Delta vs TMPIMAGE185

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE185:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE185 census scan: `phase-assets177`, `phase-hangsynth131`, `phase-health172`, `phase-photorec29`.
New at census snapshot scan: `phase-assets178`, `phase-hangsynth132`, `phase-health173`, `phase-push237`, `phase-status144`.
Changed continuing: none of the continuing nonzero dirs changed size (guard/ipa/muperfect delta 0).
Phase dirs excl. own 30 -> 31 (+1; +5 new (assets178, hangsynth132, health173, push237, status144) -4 gone (assets177, hangsynth131, health172, photorec29) = +1; scan snapshot 31, endprobe 31).
Depth≤2 nonzero total 7622319 -> 7619986 (-2333; gone nonzero -7179 (phase-assets177 2846, phase-health172 1849, phase-photorec29 2484),
new nonzero +4846 (2915 (phase-assets178), 1931 (phase-hangsynth132)),
new zero +3 dirs (phase-health173, phase-push237, phase-status144),
changed continuing +0,
gone zero -1 dir (phase-hangsynth131),
guard/ipa/muperfect delta 0,
net -2333).
Arithmetic: 7619986-7622319=-2333
Arithmetic: 1366767010-1366769343=-2333
Arithmetic: 1367089841-1367092174=-2333
Arithmetic: 31-30=1
Arithmetic: 6-7=-1
Arithmetic: 25-23=2
Arithmetic: 7619986+2333=7622319
Arithmetic: 2846+1849+2484=7179
Arithmetic: 2915+1931=4846
Arithmetic: -7179+4846=-2333
Arithmetic: 1668659+11997+5816676+117808+2915+1931=7619986
Arithmetic: 929689528+430722241+6232587+117808+2915+1931=1366767010
Arithmetic: 1366767010+322831=1367089841
DU nonzero total 1366769343 -> 1366767010 (-2333). All-phase du
total 1367092174 -> 1367089841 (-2333). Zero count 23 -> 25
(depth≤2; gone zero hangsynth131, gone nonzero assets177/health172/photorec29, new nonzero assets178/hangsynth132, new zero health173/push237/status144).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS178 audit ABSENT at lane-start read, PRESENT at probe and at endprobe, scratch PRESENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:50:15. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.569h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.637h) |
| tmp/phase-assets178 | 2915 | 2915 | 1 | 2026-12-12T07:49:44+02:00 | 2026-12-12T07:49:44+02:00 | ACTIVE briefed (<24h, 0.008h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.938h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.186h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.874h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.110h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.606h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.844h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.844h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.843h) |
| tmp/phase-hangsynth132 | 1931 | 1931 | 1 | 2026-12-12T07:50:00+02:00 | 2026-12-12T07:50:00+02:00 | ACTIVE briefed (<24h, 0.004h) |
| tmp/phase-health173 | 0 | 0 | 0 | 2026-12-12T07:50:10+02:00 | 2026-12-12T07:50:10+02:00 | ACTIVE briefed zero depth≤2 (<24h, 0.001h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.843h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.125h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.837h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.838h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.837h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.610h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.490h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.388h) |
| tmp/phase-push237 | 0 | 0 | 0 | 2026-12-12T07:49:54+02:00 | 2026-12-12T07:49:54+02:00 | ACTIVE briefed zero depth≤2 (<24h, 0.006h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.789h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.789h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.788h) |
| tmp/phase-status144 | 0 | 0 | 0 | 2026-12-12T07:49:11+02:00 | 2026-12-12T07:49:11+02:00 | ACTIVE briefed zero depth≤2 (<24h, 0.018h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.788h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.001h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.388h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.488h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.798h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release155 tmp/phase-phoneready31 no dir at snapshot scan.
Endprobe churn: +0 31 -> 31 excl. own (listdir only, no new/gone); sibling snapshots probe vs endprobe substantively identical.
ASSETS178 sibling audit ABSENT at lane-start read, PRESENT at probe and at endprobe (19340 B, logs 3, scratch PRESENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
5 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7619986 B; nonzero `du -sb` total
1366767010 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367089841 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.747h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.125h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.890h old); touch newest 2026-12-11T19:50:13+02:00 (12.001h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:50:15+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE185/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:50:15+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE185 tokens
(untouched vs TMPIMAGE185); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.606 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.110 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.610 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:50:15+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.606h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.110h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.610h remaining). Live depth≤2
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
status144/release155/hangsynth132/health173/assets178/phoneready31/push237/tmpimage186 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE185 hours 12.631/14.135/12.635 at its probe, TMPIMAGE184 hours 12.668/14.172/12.672, TMPIMAGE183 hours 12.696/14.200/12.700 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage186.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7619986,
NONZERO_TOTAL_BYTES_DU 1366767010, ALL_PHASE_DU_TOTAL 1367089841,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.606/14.110/12.610,
prior 12.631/14.135/12.635,
prior 12.668/14.172/12.672,
prior 12.696/14.200/12.700,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status144
tmp/phase-release155 tmp/phase-hangsynth132
tmp/phase-health173 tmp/phase-assets178
tmp/phase-phoneready31 tmp/phase-push237
tmp/phase-tmpimage186
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets177
tmp/phase-hangsynth131 tmp/phase-health172
tmp/phase-release153 tmp/phase-status143
tmp/phase-photorec29
tmp/stockxbl/xbl.elf,
delta arithmetic 7619986-7622319=-2333,
1366767010-1366769343=-2333, 1367089841-1367092174=-2333,
31-30=1, 6-7=-1, 25-23=2,
7721402368, 7729848320, 7729963008, 7738093568, 7739711488, 7757783040, 7763193856,
-2333, -8445952,
12.747, 12.125, 12.001, 9.890,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage186-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage186/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage186-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage186-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage186-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage186-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage186.py`,
`logs/phase-tmpimage186-*.log`.
