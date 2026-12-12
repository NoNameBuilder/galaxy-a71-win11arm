# TMPIMAGE169 audit — `tmp/phase-*` census #169 (REPORT ONLY)

Lane TMPIMAGE169. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage169/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage169-*.log`.
Harness: `scripts/test-tmpimage169.py`.

Sources read: `TMPIMAGE168-AUDIT.md` (31 dirs excl. own, 7 nonzero
7624697 B depth≤2 / 1366771721 B du, 24 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 13.125h /
drivers2 14.629h / pack10 13.129h remaining then at
2026-12-12T07:19:06+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS162-AUDIT.md` sibling
snapshot-or-absent (ABSENT at probe and at endprobe
this lane, logs 0, scratch PRESENT; see below).
Primary evidence: `logs/phase-tmpimage169-census.log` (probe
2026-12-12T07:20:59+02:00, cutoff 2026-12-11T07:20:59+02:00;
end listdir re-check in same log 2026-12-12T07:21:00+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status134 audit ABSENT logs 1 scratch PRESENT;
release140 audit PRESENT 27139 logs 6 scratch ABSENT;
hangsynth122 audit ABSENT logs 6 scratch ABSENT
(root `HANGSYNTH122-AUDIT.md` ABSENT, acpi audit PRESENT 91442);
health161 audit PRESENT 21778 logs 20 scratch ABSENT;
assets162 audit ABSENT logs 0 scratch PRESENT;
stockready31 audit PRESENT 10647 logs 2 scratch ABSENT;
push224 audit ABSENT logs 1 scratch PRESENT;
tmpimage169 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status134 phase-release140 phase-hangsynth122 phase-health161 phase-assets162 phase-stockready31 phase-push224 phase-tmpimage169.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (assets162 present 2719 B, push224 present 0 B, status134 present 5682 B; release140/hangsynth122/health161/stockready31 no dir at snapshot).
Own `phase-tmpimage169` excluded from counts.
Churn TMPIMAGE168 probe (07:19:06) -> this probe scan (07:20:59):
`phase-assets161`, `phase-hangsynth122`, `phase-health161`, `phase-release140`, `phase-status133` gone vs TMPIMAGE168 census;
`phase-assets162`, `phase-health162`, `phase-push224`, `phase-status134` dirs new at census snapshot vs TMPIMAGE168 census;
guard trio + ipa + muperfect unchanged;
ASSETS162 audit ABSENT at probe (logs 0, scratch PRESENT) and at endprobe (logs 0, scratch PRESENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:20:59 -> 07:21:00: dir list none (30 -> 30 excl. own, listdir only, no new/gone);
sibling snapshots identical at probe vs endprobe except stockready31 logs 2 -> 3 (status134/release140/hangsynth122/health161/assets162/stockready31/push224/tmpimage169 identical audit/scratch; stockready31 logs churn only).

Disk watch: census-live DF_FREE_LIVE 7817240576 at probe
(census log). TMPIMAGE168 probe token 7826722816, TMPIMAGE167 probe token 7827406848, TMPIMAGE166 probe token 7837749248, TMPIMAGE165 probe token 7844392960, TMPIMAGE164 probe token 7852814336, TMPIMAGE163 probe token 7866617856, TMPIMAGE162 probe token 7867883520, ASSETS160 start token 7830740992, ASSETS160 end token 7830122496 carried here in arithmetic.
Arithmetic: 7817240576-7826722816=-9482240
Arithmetic: 7817240576-7827406848=-10166272
Arithmetic: 7817240576-7837749248=-20508672
Arithmetic: 7817240576-7844392960=-27152384
Arithmetic: 7817240576-7852814336=-35573760
Arithmetic: 7817240576-7866617856=-49377280
Arithmetic: 7817240576-7867883520=-50642944
Arithmetic: 7817240576-7830740992=-13500416
Arithmetic: 7817240576-7830122496=-12881920
Live free vs TMPIMAGE168 probe by -9482240 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7817240576 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7623541
- NONZERO_TOTAL_BYTES_DU 1366770565
- ALL_PHASE_DU_TOTAL 1367093396
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7817240576

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-168 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage169` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status134/release140/hangsynth122/health161/assets162/stockready31/push224 + own — status134/assets162/push224 present scratch, release140/hangsynth122/health161/stockready31 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa; phase-health162 new dir not in briefed ACTIVE list this lane, <24h, conservatively ACTIVE-UNKNOWN; phase-assets162 briefed ACTIVE this lane (supersedes assets161), now present; phase-status134 briefed ACTIVE (supersedes status133) and present; phase-push224 briefed ACTIVE (supersedes push223) and present; phase-release140 briefed ACTIVE but no dir at snapshot; phase-hangsynth122 briefed ACTIVE but no dir at snapshot; phase-health161 briefed ACTIVE but no dir at snapshot; phase-stockready31 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE168

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE168:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE168 census scan: `phase-assets161`, `phase-hangsynth122`, `phase-health161`, `phase-release140`, `phase-status133`.
New at census snapshot scan: `phase-assets162`, `phase-health162`, `phase-push224`, `phase-status134`.
Changed continuing: none (guard/ipa/muperfect unchanged; remaining continuing dirs zero unchanged); assets161 superseded by assets162, status133 superseded by status134, health161 superseded by health162 dir (health162 not briefed ACTIVE this lane).
Phase dirs excl. own 31 -> 30 (-1; +4 new -5 gone = -1; scan snapshot 30, endprobe 30).
Depth≤2 nonzero total 7624697 -> 7623541 (-1156; gone nonzero -9557 (phase-assets161 2450 + phase-health161 3785 + phase-release140 3322),
new nonzero +8401 (phase-assets162 2719 + phase-status134 5682),
new zero +0 (phase-health162 0 + phase-push224 0),
guard/ipa/muperfect delta 0,
net -1156).
Arithmetic: 7623541-7624697=-1156
Arithmetic: 1366770565-1366771721=-1156
Arithmetic: 1367093396-1367094552=-1156
Arithmetic: 30-31=-1
Arithmetic: 6-7=-1
Arithmetic: 24-24=0
Arithmetic: 2450+3785+3322=9557
Arithmetic: 2719+5682=8401
Arithmetic: 9557-8401=1156
Arithmetic: 7624697-9557=7615140
Arithmetic: 7615140+2719=7617859
Arithmetic: 7617859+5682=7623541
Arithmetic: 1366771721-9557=1366762164
Arithmetic: 1366762164+2719=1366764883
Arithmetic: 1366764883+5682=1366770565
Arithmetic: 1367094552-9557=1367084995
Arithmetic: 1367084995+8401=1367093396
Arithmetic: 11997+1668659+117808+2719+5682+5816676=7623541
Arithmetic: 430722241+929689528+117808+2719+5682+6232587=1366770565
Arithmetic: 1366770565+322831=1367093396
DU nonzero total 1366771721 -> 1366770565 (-1156). All-phase du
total 1367094552 -> 1367093396 (-1156). Zero count 24 -> 24
(depth≤2; gone zero hangsynth122/status133, new zero health162/push224, gone nonzero assets161/health161/release140, new nonzero assets162/status134).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS162 audit ABSENT at probe and endprobe, scratch PRESENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:20:59. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.081h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.150h) |
| tmp/phase-assets162 | 2719 | 2719 | 1 | 2026-12-12T07:20:54+02:00 | 2026-12-12T07:20:54+02:00 | ACTIVE briefed (<24h, 0.001h; new) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.451h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.698h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.387h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.598h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.094h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.357h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.356h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.355h) |
| tmp/phase-health162 | 0 | 0 | 0 | 2026-12-12T07:20:53+02:00 | 2026-12-12T07:20:53+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.002h; new dir, not briefed ACTIVE this lane) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.355h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.637h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.349h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.350h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.349h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.098h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.002h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.900h) |
| tmp/phase-push224 | 0 | 0 | 0 | 2026-12-12T07:19:50+02:00 | 2026-12-12T07:19:50+02:00 | ACTIVE briefed (<24h, 0.019h; new; depth≤2 zero) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.301h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.301h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.301h) |
| tmp/phase-status134 | 5682 | 5682 | 1 | 2026-12-12T07:20:18+02:00 | 2026-12-12T07:20:18+02:00 | ACTIVE briefed (<24h, 0.011h; new) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.300h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.513h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.900h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.001h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.310h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release140, tmp/phase-hangsynth122, tmp/phase-health161, tmp/phase-stockready31 no dir at snapshot scan.
Endprobe churn: none 30 -> 30 excl. own (listdir only); sibling snapshots identical probe vs endprobe except stockready31 logs 2 -> 3.
ASSETS162 sibling audit ABSENT at probe and at endprobe (logs 0, scratch PRESENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7623541 B; nonzero `du -sb` total
1366770565 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367093396 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.259h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.637h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.402h old); touch newest 2026-12-11T19:50:13+02:00 (11.513h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:20:59+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE168/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:20:59+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE168 tokens
(untouched vs TMPIMAGE168); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.094 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.598 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.098 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:20:59+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.094h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.598h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.098h remaining). Live depth≤2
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
status134/release140/hangsynth122/health161/assets162/stockready31/push224/tmpimage169 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE168 hours 13.125/14.629/13.129 at
its probe, TMPIMAGE167 hours 13.153/14.657/13.157, TMPIMAGE166 hours 13.182/14.686/13.186 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage169.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7623541,
NONZERO_TOTAL_BYTES_DU 1366770565, ALL_PHASE_DU_TOTAL 1367093396,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.094/14.598/13.098,
prior 13.125/14.629/13.129,
prior 13.153/14.657/13.157,
prior 13.182/14.686/13.186,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status134
tmp/phase-release140 tmp/phase-hangsynth122
tmp/phase-health161 tmp/phase-assets162
tmp/phase-stockready31 tmp/phase-push224
tmp/phase-tmpimage169
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health162
tmp/stockxbl/xbl.elf,
delta arithmetic 7623541-7624697=-1156,
1366770565-1366771721=-1156, 1367093396-1367094552=-1156,
30-31=-1, 6-7=-1, 24-24=0,
7817240576, 7826722816, 7827406848, 7837749248,
-1156, 8401, 9557, -9482240,
12.259, 11.637, 11.513, 9.402,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage169-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage169/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage169-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage169-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage169-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage169-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage169.py`,
`logs/phase-tmpimage169-*.log`.
