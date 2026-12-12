# TMPIMAGE171 audit — `tmp/phase-*` census #171 (REPORT ONLY)

Lane TMPIMAGE171. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage171/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage171-*.log`.
Harness: `scripts/test-tmpimage171.py`.

Sources read: `TMPIMAGE170-AUDIT.md` (29 dirs excl. own, 5 nonzero
7620822 B depth≤2 / 1366767846 B du, 24 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 13.072h /
drivers2 14.576h / pack10 13.076h remaining then at
2026-12-12T07:22:18+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS163-AUDIT.md` sibling
snapshot-or-absent (PRESENT at probe and at endprobe
this lane, 47104 B logs 5, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage171-census.log` (probe
2026-12-12T07:24:05+02:00, cutoff 2026-12-11T07:24:05+02:00;
end listdir re-check in same log 2026-12-12T07:24:06+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status135 audit ABSENT logs 1 scratch PRESENT;
release142 audit PRESENT 27078 logs 5 scratch ABSENT;
hangsynth123 audit ABSENT logs 6 scratch ABSENT
(root `HANGSYNTH123-AUDIT.md` ABSENT, acpi audit PRESENT 104981);
health163 audit PRESENT 21359 logs 20 scratch ABSENT;
assets163 audit PRESENT 47104 logs 5 scratch ABSENT;
pitgate26 audit PRESENT 8526 logs 4 scratch ABSENT;
push225 audit PRESENT 4322 logs 4 scratch ABSENT;
tmpimage171 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status135 phase-release142 phase-hangsynth123 phase-health163 phase-assets163 phase-pitgate26 phase-push225 phase-tmpimage171.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
1 of 7 briefed slots excl. own (status135 present 3766 B; release142/hangsynth123/health163/assets163/pitgate26/push225 no dir at snapshot).
Own `phase-tmpimage171` excluded from counts.
Churn TMPIMAGE170 probe (07:22:18) -> this probe scan (07:24:05):
`phase-hangsynth123`, `phase-push225`, `phase-status134` gone vs TMPIMAGE170 census;
`phase-status135` dir new at census snapshot vs TMPIMAGE170 census;
guard trio + ipa + muperfect unchanged;
ASSETS163 audit PRESENT at probe (47104 B, logs 5, scratch ABSENT) and at endprobe (same; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:24:05 -> 07:24:06: dir list none (27 -> 27 excl. own, listdir only, no new/gone);
sibling snapshots identical at probe vs endprobe except pitgate26 logs 4 -> 6 (status135/release142/hangsynth123/health163/assets163/push225/tmpimage170 identical audit/scratch/logs; pitgate26 audit 8526 scratch ABSENT at both).

Disk watch: census-live DF_FREE_LIVE 7805325312 at probe
(census log). TMPIMAGE170 probe token 7810498560, TMPIMAGE169 probe token 7817240576, TMPIMAGE168 probe token 7826722816, TMPIMAGE167 probe token 7827406848, TMPIMAGE166 probe token 7837749248, TMPIMAGE165 probe token 7844392960, TMPIMAGE164 probe token 7852814336, TMPIMAGE163 probe token 7866617856, TMPIMAGE162 probe token 7867883520, ASSETS160 start token 7830740992, ASSETS160 end token 7830122496 carried here in arithmetic.
Arithmetic: 7805325312-7810498560=-5173248
Arithmetic: 7805325312-7817240576=-11915264
Arithmetic: 7805325312-7826722816=-21397504
Arithmetic: 7805325312-7827406848=-22081536
Arithmetic: 7805325312-7837749248=-32423936
Arithmetic: 7805325312-7844392960=-39067648
Arithmetic: 7805325312-7852814336=-47489024
Arithmetic: 7805325312-7866617856=-61292544
Arithmetic: 7805325312-7867883520=-62558208
Arithmetic: 7805325312-7830740992=-25415680
Arithmetic: 7805325312-7830122496=-24797184
Live free vs TMPIMAGE170 probe by -5173248 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7805325312 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 27
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7618906
- NONZERO_TOTAL_BYTES_DU 1366765930
- ALL_PHASE_DU_TOTAL 1367088761
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7805325312

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-170 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage171` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status135/release142/hangsynth123/health163/assets163/pitgate26/push225 + own — status135 present scratch, release142/hangsynth123/health163/assets163/pitgate26/push225 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa; phase-health163 briefed ACTIVE this lane but no dir at snapshot, supersedes health162 dir gone vs TMPIMAGE170; phase-assets163 briefed ACTIVE this lane but no dir at snapshot (supersedes assets162); phase-status135 briefed ACTIVE and present (supersedes status134 gone); phase-push225 briefed ACTIVE and present in TMPIMAGE170 but no dir at snapshot this lane; phase-release142 briefed ACTIVE but no dir at snapshot (supersedes release141); phase-hangsynth123 briefed ACTIVE but no dir at snapshot (gone vs TMPIMAGE170); phase-pitgate26 briefed ACTIVE this lane but no dir at snapshot).

## Delta vs TMPIMAGE170

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE170:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE170 census scan: `phase-hangsynth123`, `phase-push225`, `phase-status134`.
New at census snapshot scan: `phase-status135`.
Changed continuing: none (guard/ipa/muperfect unchanged; remaining continuing dirs zero unchanged); status134 superseded by status135, release141 superseded by release142 (both no dir), health162 superseded by health163 (no dir), assets162 superseded by assets163 (no dir), pitgate26 briefed new this lane (no dir), stocksess29 no longer in briefed ACTIVE set this lane (no dir in either census).
Phase dirs excl. own 29 -> 27 (-2; +1 new -3 gone = -2; scan snapshot 27, endprobe 27).
Depth≤2 nonzero total 7620822 -> 7618906 (-1916; gone nonzero -5682 (phase-status134 5682),
new nonzero +3766 (phase-status135),
new zero +0,
gone zero +0 dirs counted in zero delta below,
guard/ipa/muperfect delta 0,
net -1916).
Arithmetic: 7618906-7620822=-1916
Arithmetic: 1366765930-1366767846=-1916
Arithmetic: 1367088761-1367090677=-1916
Arithmetic: 27-29=-2
Arithmetic: 5-5=0
Arithmetic: 22-24=-2
Arithmetic: 7620822-1916=7618906
Arithmetic: 1366767846-1916=1366765930
Arithmetic: 1367090677-1916=1367088761
Arithmetic: 11997+1668659+117808+5816676+3766=7618906
Arithmetic: 430722241+929689528+117808+6232587+3766=1366765930
Arithmetic: 1366765930+322831=1367088761
DU nonzero total 1366767846 -> 1366765930 (-1916). All-phase du
total 1367090677 -> 1367088761 (-1916). Zero count 24 -> 22
(depth≤2; gone zero hangsynth123/push225, gone nonzero status134, new nonzero status135, new zero none).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS163 audit PRESENT at probe and endprobe, scratch ABSENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:24:05. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.133h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.201h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.502h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.750h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.438h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.546h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.042h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.408h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.408h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.407h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.407h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.688h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.401h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.402h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.400h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.046h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.054h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.952h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.353h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.352h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.352h) |
| tmp/phase-status135 | 3766 | 3766 | 1 | 2026-12-12T07:23:06+02:00 | 2026-12-12T07:24:00+02:00 | ACTIVE briefed (<24h, 0.001h newest / 0.016h dir; new) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.352h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.564h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.952h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.052h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.362h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release142, tmp/phase-hangsynth123, tmp/phase-health163, tmp/phase-assets163, tmp/phase-pitgate26, tmp/phase-push225 no dir at snapshot scan.
Endprobe churn: none 27 -> 27 excl. own (listdir only); sibling snapshots identical probe vs endprobe except pitgate26 logs 4 -> 6.
ASSETS163 sibling audit PRESENT at probe and at endprobe (47104 B, logs 5, scratch ABSENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 27 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
1 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7618906 B; nonzero `du -sb` total
1366765930 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367088761 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.311h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.688h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.454h old); touch newest 2026-12-11T19:50:13+02:00 (11.564h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:24:05+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE170/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:24:05+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE170 tokens
(untouched vs TMPIMAGE170); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.042 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.546 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.046 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:24:05+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.042h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.546h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.046h remaining). Live depth≤2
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
status135/release142/hangsynth123/health163/assets163/pitgate26/push225/tmpimage171 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE170 hours 13.072/14.576/13.076 at
its probe, TMPIMAGE169 hours 13.094/14.598/13.098, TMPIMAGE168 hours 13.125/14.629/13.129 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage171.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 27, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7618906,
NONZERO_TOTAL_BYTES_DU 1366765930, ALL_PHASE_DU_TOTAL 1367088761,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.042/14.546/13.046,
prior 13.072/14.576/13.076,
prior 13.094/14.598/13.098,
prior 13.125/14.629/13.129,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status135
tmp/phase-release142 tmp/phase-hangsynth123
tmp/phase-health163 tmp/phase-assets163
tmp/phase-pitgate26 tmp/phase-push225
tmp/phase-tmpimage171
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7618906-7620822=-1916,
1366765930-1366767846=-1916, 1367088761-1367090677=-1916,
27-29=-2, 5-5=0, 22-24=-2,
7805325312, 7810498560, 7817240576, 7826722816,
-1916, -5173248,
12.311, 11.688, 11.564, 9.454,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage171-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage171/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage171-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage171-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage171-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage171-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage171.py`,
`logs/phase-tmpimage171-*.log`.
