# TMPIMAGE168 audit — `tmp/phase-*` census #168 (REPORT ONLY)

Lane TMPIMAGE168. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage168/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage168-*.log`.
Harness: `scripts/test-tmpimage168.py`.

Sources read: `TMPIMAGE167-AUDIT.md` (29 dirs excl. own, 5 nonzero
7646029 B depth≤2 / 1366793053 B du, 24 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 13.153h /
drivers2 14.657h / pack10 13.157h remaining then at
2026-12-12T07:17:26+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS161-AUDIT.md` sibling
snapshot-or-absent (ABSENT at probe and at endprobe
this lane, logs 3, scratch PRESENT; see below).
Primary evidence: `logs/phase-tmpimage168-census.log` (probe
2026-12-12T07:19:06+02:00, cutoff 2026-12-11T07:19:06+02:00;
end listdir re-check in same log 2026-12-12T07:19:07+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status133 audit PRESENT 45714 logs 1 scratch PRESENT;
release140 audit ABSENT logs 1 scratch PRESENT;
hangsynth122 audit ABSENT logs 0 scratch PRESENT
(root `HANGSYNTH122-AUDIT.md` ABSENT, acpi audit ABSENT);
health161 audit ABSENT logs 0 scratch PRESENT;
assets161 audit ABSENT logs 3 scratch PRESENT;
phoneready28 audit PRESENT 10186 logs 2 scratch ABSENT;
push223 audit PRESENT 4713 logs 4 scratch ABSENT;
tmpimage168 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status133 phase-release140 phase-hangsynth122 phase-health161 phase-assets161 phase-phoneready28 phase-push223 phase-tmpimage168.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
5 of 7 briefed slots excl. own (assets161 present 2450 B, hangsynth122 present 0 B, health161 present 3785 B, release140 present 3322 B, status133 present 0 B; phoneready28/push223 no dir at snapshot).
Own `phase-tmpimage168` excluded from counts.
Churn TMPIMAGE167 probe (07:17:26) -> this probe scan (07:19:06):
`phase-hangsynth121`, `phase-push223`, `phase-shafix79` gone vs TMPIMAGE167 census;
`phase-assets161`, `phase-hangsynth122`, `phase-health161`, `phase-release140`, `phase-status133` dirs new at census snapshot vs TMPIMAGE167 census;
guard trio + ipa + muperfect unchanged;
ASSETS161 audit ABSENT at probe (logs 3, scratch PRESENT) and at endprobe (logs 3, scratch PRESENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:19:06 -> 07:19:07: dir list none (31 -> 31 excl. own, listdir only, no new/gone);
sibling snapshots identical at probe vs endprobe except health161 logs 0 -> 5 (status133/release140/hangsynth122/health161 audit+scratch/assets161/phoneready28/push223/tmpimage168 identical audit/scratch; health161 logs churn only).

Disk watch: census-live DF_FREE_LIVE 7826722816 at probe
(census log). TMPIMAGE167 probe token 7827406848, TMPIMAGE166 probe token 7837749248, TMPIMAGE165 probe token 7844392960, TMPIMAGE164 probe token 7852814336, TMPIMAGE163 probe token 7866617856, TMPIMAGE162 probe token 7867883520, ASSETS160 start token 7830740992, ASSETS160 end token 7830122496 carried here in arithmetic.
Arithmetic: 7826722816-7827406848=-684032
Arithmetic: 7826722816-7837749248=-11026432
Arithmetic: 7826722816-7844392960=-17670144
Arithmetic: 7826722816-7852814336=-26091520
Arithmetic: 7826722816-7866617856=-39895040
Arithmetic: 7826722816-7867883520=-41160704
Arithmetic: 7826722816-7830740992=-4018176
Arithmetic: 7826722816-7830122496=-3399680
Live free vs TMPIMAGE167 probe by -684032 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7826722816 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7624697
- NONZERO_TOTAL_BYTES_DU 1366771721
- ALL_PHASE_DU_TOTAL 1367094552
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7826722816

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-167 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage168` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status133/release140/hangsynth122/health161/assets161/phoneready28/push223 + own — status133/release140/hangsynth122/health161/assets161 present scratch, phoneready28/push223 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa; phase-hangsynth122 briefed ACTIVE this lane (supersedes hangsynth121), now present 0 B; phase-health161 briefed ACTIVE and present; phase-assets161 briefed ACTIVE and present; phase-release140 briefed ACTIVE and present; phase-status133 briefed ACTIVE and present; phase-phoneready28 briefed ACTIVE but no dir at snapshot; phase-push223 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE167

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE167:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE167 census scan: `phase-hangsynth121`, `phase-push223`, `phase-shafix79`.
New at census snapshot scan: `phase-assets161`, `phase-hangsynth122`, `phase-health161`, `phase-release140`, `phase-status133`.
Changed continuing: none (guard/ipa/muperfect unchanged; remaining continuing dirs zero unchanged); hangsynth121 superseded by hangsynth122.
Phase dirs excl. own 29 -> 31 (+2; +5 new -3 gone = +2; scan snapshot 31, endprobe 31).
Depth≤2 nonzero total 7646029 -> 7624697 (-21332; gone nonzero -30889 (phase-hangsynth121 30889),
new nonzero +9557 (phase-assets161 2450 + phase-health161 3785 + phase-release140 3322),
new zero +0 (phase-hangsynth122 0 + phase-status133 0),
guard/ipa/muperfect delta 0,
net -21332).
Arithmetic: 7624697-7646029=-21332
Arithmetic: 1366771721-1366793053=-21332
Arithmetic: 1367094552-1367115884=-21332
Arithmetic: 31-29=2
Arithmetic: 7-5=2
Arithmetic: 24-24=0
Arithmetic: 2450+3785+3322=9557
Arithmetic: 30889-9557=21332
Arithmetic: 7646029-30889=7615140
Arithmetic: 7615140+2450=7617590
Arithmetic: 7617590+3785=7621375
Arithmetic: 7621375+3322=7624697
Arithmetic: 1366793053-30889=1366762164
Arithmetic: 1366762164+2450=1366764614
Arithmetic: 1366764614+3785=1366768399
Arithmetic: 1366768399+3322=1366771721
Arithmetic: 1367115884-30889=1367084995
Arithmetic: 1367084995+9557=1367094552
Arithmetic: 11997+1668659+117808+2450+3785+3322+5816676=7624697
Arithmetic: 430722241+929689528+117808+2450+3785+3322+6232587=1366771721
Arithmetic: 1366771721+322831=1367094552
DU nonzero total 1366793053 -> 1366771721 (-21332). All-phase du
total 1367115884 -> 1367094552 (-21332). Zero count 24 -> 24
(depth≤2; gone zero push223/shafix79, new zero hangsynth122/status133, gone nonzero hangsynth121, new nonzero assets161/health161/release140).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS161 audit ABSENT at probe and endprobe, scratch PRESENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:19:06. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.050h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.118h) |
| tmp/phase-assets161 | 2450 | 2450 | 1 | 2026-12-12T07:18:54+02:00 | 2026-12-12T07:18:54+02:00 | ACTIVE briefed (<24h, 0.003h; new) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.419h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.667h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.355h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.629h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.125h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.325h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.325h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.324h) |
| tmp/phase-hangsynth122 | 0 | 0 | 0 | 2026-12-12T07:18:53+02:00 | 2026-12-12T07:18:53+02:00 | ACTIVE briefed (<24h, 0.004h; new; depth≤2 zero) |
| tmp/phase-health161 | 3785 | 3785 | 1 | 2026-12-12T07:19:05+02:00 | 2026-12-12T07:19:05+02:00 | ACTIVE briefed (<24h, 0.000h; new) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.324h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.606h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.318h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.319h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.318h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.129h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.971h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.869h) |
| tmp/phase-release140 | 3322 | 3322 | 1 | 2026-12-12T07:18:54+02:00 | 2026-12-12T07:18:54+02:00 | ACTIVE briefed (<24h, 0.004h; new) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.270h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.270h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.269h) |
| tmp/phase-status133 | 0 | 0 | 0 | 2026-12-12T07:17:56+02:00 | 2026-12-12T07:17:56+02:00 | ACTIVE briefed (<24h, 0.020h; new; depth≤2 zero) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.269h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.482h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.869h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.969h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.279h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-phoneready28, tmp/phase-push223 no dir at snapshot scan.
Endprobe churn: none 31 -> 31 excl. own (listdir only); sibling snapshots identical probe vs endprobe except health161 logs 0 -> 5.
ASSETS161 sibling audit ABSENT at probe and at endprobe (logs 3, scratch PRESENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
5 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7624697 B; nonzero `du -sb` total
1366771721 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367094552 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.228h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.606h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.371h old); touch newest 2026-12-11T19:50:13+02:00 (11.482h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:19:06+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE167/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:19:06+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE167 tokens
(untouched vs TMPIMAGE167); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.125 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.629 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.129 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:19:06+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.125h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.629h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.129h remaining). Live depth≤2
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
status133/release140/hangsynth122/health161/assets161/phoneready28/push223/tmpimage168 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE167 hours 13.153/14.657/13.157 at
its probe, TMPIMAGE166 hours 13.182/14.686/13.186, TMPIMAGE165 hours 13.209/14.713/13.213 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage168.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7624697,
NONZERO_TOTAL_BYTES_DU 1366771721, ALL_PHASE_DU_TOTAL 1367094552,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.125/14.629/13.129,
prior 13.153/14.657/13.157,
prior 13.182/14.686/13.186,
prior 13.209/14.713/13.213,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status133
tmp/phase-release140 tmp/phase-hangsynth122
tmp/phase-health161 tmp/phase-assets161
tmp/phase-phoneready28 tmp/phase-push223
tmp/phase-tmpimage168
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-hangsynth121
tmp/stockxbl/xbl.elf,
delta arithmetic 7624697-7646029=-21332,
1366771721-1366793053=-21332, 1367094552-1367115884=-21332,
31-29=2, 7-5=2, 24-24=0,
7826722816, 7827406848, 7837749248, 7844392960,
-21332, 9557, 30889, -684032,
12.228, 11.606, 11.482, 9.371,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage168-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage168/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage168-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage168-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage168-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage168-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage168.py`,
`logs/phase-tmpimage168-*.log`.
