# TMPIMAGE190 audit — `tmp/phase-*` census #190 (REPORT ONLY)

Lane TMPIMAGE190. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage190/` (census script, removed
at end, verified absent; project scratch ABSENT at probe and
endprobe snapshots below — own scratch is this census dir itself).
Logs: `logs/phase-tmpimage190-*.log`.
Harness: `scripts/test-tmpimage190.py`.

Sources read: `TMPIMAGE189-AUDIT.md` (29 dirs excl. own, 7 nonzero
7663238 B depth≤2 / 1366810262 B du, 22 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 12.499h /
drivers2 14.003h / pack10 12.502h remaining then at
2026-12-12T07:56:42+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS183-AUDIT.md` sibling
snapshot-or-absent (PRESENT at lane-start reads ~07:58:12,
PRESENT at probe 22253 B, logs 7, scratch ABSENT, PRESENT at endprobe same size, logs 9 churn; see below).
Primary evidence: `logs/phase-tmpimage190-census.log` (probe
2026-12-12T07:58:45+02:00, cutoff 2026-12-11T07:58:45+02:00;
end listdir re-check in same log 2026-12-12T07:58:46+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status147 audit ABSENT logs 1 scratch PRESENT;
release159 audit PRESENT 29285 logs 6 scratch ABSENT;
hangsynth134 audit ABSENT logs 5 scratch ABSENT;
health176 audit PRESENT 23084 logs 17 scratch PRESENT;
assets183 audit PRESENT 22253 logs 7 scratch ABSENT;
photorec30 audit PRESENT 12023 logs 6 scratch ABSENT;
push240 audit ABSENT logs 0 scratch PRESENT;
tmpimage190 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status147 phase-release159 phase-hangsynth134 phase-health176 phase-assets183 phase-photorec30 phase-push240 phase-tmpimage190.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (status147/health176/push240 present; release159/hangsynth134/assets183/photorec30 no dir at snapshot).
Own `phase-tmpimage190` excluded from counts.
Churn TMPIMAGE189 probe (07:56:42) -> this probe scan (07:58:45):
`phase-assets182`, `phase-hangsynth134`, `phase-push239` dirs gone vs TMPIMAGE189 census;
`phase-health176`, `phase-push240`, `phase-status147` dirs new at census snapshot vs TMPIMAGE189 census;
guard trio + ipa + muperfect unchanged;
ASSETS183 audit PRESENT at lane-start reads (~07:58:12), PRESENT at probe (22253 B, logs 7, scratch ABSENT) and at endprobe (22253 B, logs 9, scratch ABSENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:58:45 -> 07:58:46: dir list unchanged (29 -> 29 excl. own, listdir only, no new/gone);
sibling snapshots probe vs endprobe differ only in assets183 logs 7 -> 9 (SIBLING_IDENTICAL False in census log).

Disk watch: census-live DF_FREE_LIVE 7688757248 at probe
(census log). TMPIMAGE189 probe token 7702106112, TMPIMAGE188 probe token 7712190464, TMPIMAGE187 probe token 7719309312, TMPIMAGE186 probe token 7721402368, TMPIMAGE185 probe token 7729848320, TMPIMAGE184 probe token 7729963008, TMPIMAGE183 probe token 7738093568, TMPIMAGE182 probe token 7739711488, TMPIMAGE181 probe token 7757783040, TMPIMAGE180 probe token 7763193856 carried here in arithmetic.
Arithmetic: 7688757248-7702106112=-13348864
Arithmetic: 7688757248-7712190464=-23433216
Arithmetic: 7688757248-7719309312=-30552064
Arithmetic: 7688757248-7721402368=-32645120
Arithmetic: 7688757248-7729848320=-41091072
Arithmetic: 7688757248-7729963008=-41205760
Arithmetic: 7688757248-7738093568=-49336320
Arithmetic: 7688757248-7739711488=-50954240
Arithmetic: 7688757248-7763193856=-74436608
Arithmetic: 7688757248-7757783040=-69025792
Arithmetic: 7688757248-7702106112=-13348864
Live free vs TMPIMAGE189 probe by -13348864 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7688757248 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7625075
- NONZERO_TOTAL_BYTES_DU 1366772099
- ALL_PHASE_DU_TOTAL 1367094930
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7688757248

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-189 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2, and briefed-ACTIVE zero dirs none present — status147/health176/push240 nonzero briefed present).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage190` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status147/release159/hangsynth134/health176/assets183/photorec30/push240 + own — status147/health176/push240 present, release159/hangsynth134/assets183/photorec30 no dir at snapshot);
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

## Delta vs TMPIMAGE189

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE189:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE189 census scan: `phase-assets182`, `phase-hangsynth134`, `phase-push239`.
New at census snapshot scan: `phase-health176`, `phase-push240`, `phase-status147`.
Changed continuing: none of the continuing nonzero dirs changed size (guard/ipa/muperfect delta 0).
Phase dirs excl. own 29 -> 29 (+0; +3 new (health176, push240, status147) -3 gone (assets182, hangsynth134, push239) = 0; scan snapshot 29, endprobe 29).
Depth≤2 nonzero total 7663238 -> 7625075 (-38163; gone nonzero -48098 (3136 (phase-assets182) + 42941 (phase-hangsynth134) + 2021 (phase-push239)),
new nonzero +9935 (2710 (phase-health176) + 313 (phase-push240) + 6912 (phase-status147)),
new zero +0 dir,
changed continuing +0,
gone zero -0 dir,
guard/ipa/muperfect delta 0,
net -38163).
Arithmetic: 7625075-7663238=-38163
Arithmetic: 1366772099-1366810262=-38163
Arithmetic: 1367094930-1367133093=-38163
Arithmetic: 29-29=0
Arithmetic: 7-7=0
Arithmetic: 22-22=0
Arithmetic: 7663238-38163=7625075
Arithmetic: 9935-48098=-38163
Arithmetic: -48098+9935=-38163
Arithmetic: 1668659+11997+5816676+117808+2710+313+6912=7625075
Arithmetic: 929689528+430722241+6232587+117808+2710+313+6912=1366772099
Arithmetic: 1366772099+322831=1367094930
DU nonzero total 1366810262 -> 1366772099 (-38163). All-phase du
total 1367133093 -> 1367094930 (-38163). Zero count 22 -> 22
(depth≤2; gone nonzero assets182/hangsynth134/push239, new nonzero health176/push240/status147).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS183 audit PRESENT at lane-start reads, PRESENT at probe and at endprobe, scratch ABSENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:58:45. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.711h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.779h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.080h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.328h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.016h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.969h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.464h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.986h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.986h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.985h) |
| tmp/phase-health176 | 2710 | 2710 | 2 | 2026-12-12T07:57:49+02:00 | 2026-12-12T07:57:49+02:00 | ACTIVE briefed (<24h, 0.016h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.985h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.266h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.979h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.980h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.978h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.468h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.632h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.530h) |
| tmp/phase-push240 | 313 | 313 | 2 | 2026-12-12T07:58:14+02:00 | 2026-12-12T07:58:14+02:00 | ACTIVE briefed (<24h, 0.009h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.931h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.930h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.930h) |
| tmp/phase-status147 | 6912 | 6912 | 1 | 2026-12-12T07:57:48+02:00 | 2026-12-12T07:57:48+02:00 | ACTIVE briefed (<24h, 0.016h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.930h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.142h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.530h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.630h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.940h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release159 tmp/phase-hangsynth134 tmp/phase-assets183 tmp/phase-photorec30 no dir at snapshot scan.
Endprobe churn: +0 29 -> 29 excl. own (listdir only, no new/gone); sibling snapshots probe vs endprobe differ only assets183 logs 7 -> 9.
ASSETS183 sibling audit PRESENT at lane-start reads, PRESENT at probe and at endprobe (22253 B, logs 7 -> 9, scratch ABSENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7625075 B; nonzero `du -sb` total
1366772099 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367094930 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.889h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.266h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(10.032h old); touch newest 2026-12-11T19:50:13+02:00 (12.142h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:58:45+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE189/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:58:45+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE189 tokens
(untouched vs TMPIMAGE189); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.464 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.969 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.468 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:58:45+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.464h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.969h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.468h remaining). Live depth≤2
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
status147/release159/hangsynth134/health176/assets183/photorec30/push240/tmpimage190 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE189 hours 12.499/14.003/12.502 at its probe, TMPIMAGE188 hours 12.540/14.044/12.544, TMPIMAGE187 hours 12.565/14.069/12.569, TMPIMAGE186 hours 12.606/14.110/12.610, TMPIMAGE185 hours 12.631/14.135/12.635, TMPIMAGE184 hours 12.668/14.172/12.672, TMPIMAGE183 hours 12.696/14.200/12.700 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage190.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7625075,
NONZERO_TOTAL_BYTES_DU 1366772099, ALL_PHASE_DU_TOTAL 1367094930,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.464/13.969/12.468,
prior 12.499/14.003/12.502,
prior 12.540/14.044/12.544,
prior 12.565/14.069/12.569,
prior 12.606/14.110/12.610,
prior 12.631/14.135/12.635,
prior 12.668/14.172/12.672,
prior 12.696/14.200/12.700,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status147
tmp/phase-release159 tmp/phase-hangsynth134
tmp/phase-health176 tmp/phase-assets183
tmp/phase-photorec30 tmp/phase-push240
tmp/phase-tmpimage190
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health176 tmp/phase-push240 tmp/phase-status147
tmp/phase-assets182 tmp/phase-hangsynth134 tmp/phase-push239
tmp/stockxbl/xbl.elf,
delta arithmetic 7625075-7663238=-38163,
1366772099-1366810262=-38163, 1367094930-1367133093=-38163,
29-29=0, 7-7=0, 22-22=0,
7688757248, 7702106112, 7712190464, 7719309312, 7721402368, 7729848320, 7729963008, 7738093568, 7739711488, 7757783040, 7763193856,
-38163, -13348864,
12.889, 12.266, 12.142, 10.032,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage190-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage190/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage190-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage190-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage190-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage190-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage190.py`,
`logs/phase-tmpimage190-*.log`.
