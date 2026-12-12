# TMPIMAGE172 audit — `tmp/phase-*` census #172 (REPORT ONLY)

Lane TMPIMAGE172. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage172/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage172-*.log`.
Harness: `scripts/test-tmpimage172.py`.

Sources read: `TMPIMAGE171-AUDIT.md` (27 dirs excl. own, 5 nonzero
7618906 B depth≤2 / 1366765930 B du, 22 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 13.042h /
drivers2 14.546h / pack10 13.046h remaining then at
2026-12-12T07:24:05+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS164-AUDIT.md` sibling
snapshot-or-absent (ABSENT at probe and at endprobe
this lane, logs 3, scratch PRESENT; see below).
Primary evidence: `logs/phase-tmpimage172-census.log` (probe
2026-12-12T07:25:21+02:00, cutoff 2026-12-11T07:25:21+02:00;
end listdir re-check in same log 2026-12-12T07:25:22+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status135 audit PRESENT 42122 logs 5 scratch ABSENT;
release143 audit PRESENT 27063 logs 1 scratch PRESENT;
hangsynth124 audit ABSENT logs 1 scratch PRESENT
(root `HANGSYNTH124-AUDIT.md` ABSENT, acpi audit ABSENT);
shafix80 audit PRESENT 7583 logs 4 scratch PRESENT;
assets164 audit ABSENT logs 3 scratch PRESENT;
devsess29 audit PRESENT 19081 logs 2 scratch PRESENT;
push226 audit ABSENT logs 1 scratch PRESENT;
tmpimage172 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status135 phase-release143 phase-hangsynth124 phase-shafix80 phase-assets164 phase-devsess29 phase-push226 phase-tmpimage172.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
6 of 7 briefed slots excl. own (release143/hangsynth124/shafix80/assets164/devsess29/push226 present; status135 no dir at snapshot).
Own `phase-tmpimage172` excluded from counts.
Churn TMPIMAGE171 probe (07:24:05) -> this probe scan (07:25:21):
`phase-status135` gone vs TMPIMAGE171 census;
`phase-assets164`, `phase-devsess29`, `phase-hangsynth124`, `phase-push226`, `phase-release143`, `phase-shafix80`, `phase-status136` dirs new at census snapshot vs TMPIMAGE171 census;
guard trio + ipa + muperfect unchanged;
ASSETS164 audit ABSENT at probe (logs 3, scratch PRESENT) and at endprobe (same; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:25:21 -> 07:25:22: dir list none (33 -> 33 excl. own, listdir only, no new/gone);
sibling snapshots identical at probe vs endprobe (status135/release143/hangsynth124/shafix80/assets164/devsess29/push226/tmpimage172 identical audit/scratch/logs).

Disk watch: census-live DF_FREE_LIVE 7800160256 at probe
(census log). TMPIMAGE171 probe token 7805325312, TMPIMAGE170 probe token 7810498560, TMPIMAGE169 probe token 7817240576, TMPIMAGE168 probe token 7826722816, TMPIMAGE167 probe token 7827406848, TMPIMAGE166 probe token 7837749248, TMPIMAGE165 probe token 7844392960, TMPIMAGE164 probe token 7852814336, TMPIMAGE163 probe token 7866617856, TMPIMAGE162 probe token 7867883520, ASSETS160 start token 7830740992, ASSETS160 end token 7830122496 carried here in arithmetic.
Arithmetic: 7800160256-7805325312=-5165056
Arithmetic: 7800160256-7810498560=-10338304
Arithmetic: 7800160256-7817240576=-17080320
Arithmetic: 7800160256-7826722816=-26562560
Arithmetic: 7800160256-7827406848=-27246592
Arithmetic: 7800160256-7837749248=-37588992
Arithmetic: 7800160256-7844392960=-44232704
Arithmetic: 7800160256-7852814336=-52654080
Arithmetic: 7800160256-7866617856=-66457600
Arithmetic: 7800160256-7867883520=-67723264
Arithmetic: 7800160256-7830740992=-30580736
Arithmetic: 7800160256-7830122496=-29962240
Live free vs TMPIMAGE171 probe by -5165056 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7800160256 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 33
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 26
- NONZERO_TOTAL_BYTES_DEPTH2 7657905
- NONZERO_TOTAL_BYTES_DU 1366804929
- ALL_PHASE_DU_TOTAL 1367127760
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7800160256

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-171 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (26; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage172` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status135/release143/hangsynth124/shafix80/assets164/devsess29/push226 + own — status135 no dir at snapshot, release143/hangsynth124/shafix80/assets164/devsess29/push226 present);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa; phase-status135 briefed ACTIVE this lane but no dir at snapshot, superseded by phase-status136 new dir (ACTIVE-UNKNOWN, not briefed); phase-release143 briefed ACTIVE supersedes release142 gone vs TMPIMAGE171; phase-hangsynth124 briefed ACTIVE supersedes hangsynth123 gone vs TMPIMAGE171; phase-assets164 briefed ACTIVE supersedes assets163 no dir in TMPIMAGE171; phase-devsess29 briefed ACTIVE new this lane; phase-shafix80 briefed ACTIVE new this lane; phase-push226 briefed ACTIVE supersedes push225 gone vs TMPIMAGE171).

## Delta vs TMPIMAGE171

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE171:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE171 census scan: `phase-status135`.
New at census snapshot scan: `phase-assets164`, `phase-devsess29`, `phase-hangsynth124`, `phase-push226`, `phase-release143`, `phase-shafix80`, `phase-status136`.
Changed continuing: none (guard/ipa/muperfect unchanged; remaining continuing dirs zero unchanged); status135 superseded by status136 (ACTIVE-UNKNOWN), release142 superseded by release143, hangsynth123 superseded by hangsynth124, assets163 superseded by assets164, push225 superseded by push226, health163/pitgate26 no longer in briefed ACTIVE set this lane (no dir in either census).
Phase dirs excl. own 27 -> 33 (+6; +7 new -1 gone = +6; scan snapshot 33, endprobe 33).
Depth≤2 nonzero total 7618906 -> 7657905 (+38999; gone nonzero -3766 (phase-status135 3766),
new nonzero +42765 (phase-assets164 2444 + phase-hangsynth124 32789 + phase-push226 7532),
new zero +4 dirs (devsess29/release143/shafix80/status136),
gone zero +0 dirs counted in zero delta below,
guard/ipa/muperfect delta 0,
net +38999).
Arithmetic: 7657905-7618906=38999
Arithmetic: 1366804929-1366765930=38999
Arithmetic: 1367127760-1367088761=38999
Arithmetic: 33-27=6
Arithmetic: 7-5=2
Arithmetic: 26-22=4
Arithmetic: 7618906+38999=7657905
Arithmetic: 1366765930+38999=1366804929
Arithmetic: 1367088761+38999=1367127760
Arithmetic: 2444+32789+7532=42765
Arithmetic: 42765-3766=38999
Arithmetic: 1668659+11997+5816676+117808+2444+32789+7532=7657905
Arithmetic: 929689528+430722241+6232587+117808+2444+32789+7532=1366804929
Arithmetic: 1366804929+322831=1367127760
DU nonzero total 1366765930 -> 1366804929 (+38999). All-phase du
total 1367088761 -> 1367127760 (+38999). Zero count 22 -> 26
(depth≤2; gone nonzero status135, new nonzero assets164/hangsynth124/push226, new zero devsess29/release143/shafix80/status136).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS164 audit ABSENT at probe and endprobe, scratch PRESENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:25:21. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.154h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.222h) |
| tmp/phase-assets164 | 2444 | 2444 | 1 | 2026-12-12T07:25:05+02:00 | 2026-12-12T07:25:05+02:00 | ACTIVE briefed (<24h, 0.005h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.523h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.771h) |
| tmp/phase-devsess29 | 0 | 0 | 0 | 2026-12-12T07:24:56+02:00 | 2026-12-12T07:24:56+02:00 | ZERO ACTIVE briefed (<24h, 0.007h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.460h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.525h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.021h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.429h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.429h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.428h) |
| tmp/phase-hangsynth124 | 32789 | 32789 | 1 | 2026-12-12T07:25:20+02:00 | 2026-12-12T07:25:20+02:00 | ACTIVE briefed (<24h, 0.000h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.428h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.710h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.422h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.423h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.422h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.025h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.075h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.973h) |
| tmp/phase-push226 | 7532 | 7532 | 1 | 2026-12-12T07:24:55+02:00 | 2026-12-12T07:24:55+02:00 | ACTIVE briefed (<24h, 0.007h) |
| tmp/phase-release143 | 0 | 0 | 0 | 2026-12-12T07:24:59+02:00 | 2026-12-12T07:24:59+02:00 | ZERO ACTIVE briefed (<24h, 0.006h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.374h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.374h) |
| tmp/phase-shafix80 | 0 | 0 | 0 | 2026-12-12T07:24:56+02:00 | 2026-12-12T07:24:56+02:00 | ZERO ACTIVE briefed (<24h, 0.007h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.373h) |
| tmp/phase-status136 | 0 | 0 | 0 | 2026-12-12T07:25:14+02:00 | 2026-12-12T07:25:14+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.002h; new, supersedes status135) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.373h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.586h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.973h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.073h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.383h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status135 no dir at snapshot scan.
Endprobe churn: none 33 -> 33 excl. own (listdir only); sibling snapshots identical probe vs endprobe.
ASSETS164 sibling audit ABSENT at probe and at endprobe (logs 3, scratch PRESENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 33 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 26 depth≤2; briefed-ACTIVE dirs present
6 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7657905 B; nonzero `du -sb` total
1366804929 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367127760 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.332h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.710h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.475h old); touch newest 2026-12-11T19:50:13+02:00 (11.586h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:25:21+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE171/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:25:21+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE171 tokens
(untouched vs TMPIMAGE171); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.021 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.525 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.025 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:25:21+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.021h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.525h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.025h remaining). Live depth≤2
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
status135/release143/hangsynth124/shafix80/assets164/devsess29/push226/tmpimage172 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE171 hours 13.042/14.546/13.046 at
its probe, TMPIMAGE170 hours 13.072/14.576/13.076, TMPIMAGE169 hours 13.094/14.598/13.098 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage172.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 33, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 26 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7657905,
NONZERO_TOTAL_BYTES_DU 1366804929, ALL_PHASE_DU_TOTAL 1367127760,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.021/14.525/13.025,
prior 13.042/14.546/13.046,
prior 13.072/14.576/13.076,
prior 13.094/14.598/13.098,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status135
tmp/phase-release143 tmp/phase-hangsynth124
tmp/phase-shafix80 tmp/phase-assets164
tmp/phase-devsess29 tmp/phase-push226
tmp/phase-status136
tmp/phase-tmpimage172
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7657905-7618906=38999,
1366804929-1366765930=38999, 1367127760-1367088761=38999,
33-27=6, 7-5=2, 26-22=4,
7800160256, 7805325312, 7810498560, 7817240576,
38999, -5165056,
12.332, 11.710, 11.586, 9.475,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage172-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage172/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage172-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage172-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage172-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage172-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage172.py`,
`logs/phase-tmpimage172-*.log`.
