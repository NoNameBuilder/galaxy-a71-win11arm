# TMPIMAGE110 audit — `tmp/phase-*` census #110 (REPORT ONLY)

Lane TMPIMAGE110. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage110/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage110-*.log`.
Harness: `scripts/test-tmpimage110.py`.

Sources read: `TMPIMAGE109-AUDIT.md` (27 dirs excl. own, 5 nonzero
7653030 B depth≤2 / 1366800054 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.864h /
drivers2 16.369h / pack10 14.868h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS108-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 20277 B,
logs 8, scratch ABSENT).
Primary evidence: `logs/phase-tmpimage110-census.log` (probe
2026-12-12T05:36:03+02:00, cutoff 2026-12-11T05:36:03+02:00;
end listdir re-check in same log 2026-12-12T05:36:04+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status94 audit ABSENT logs 1 scratch ABSENT;
release90 audit PRESENT 27835 logs 5 scratch ABSENT;
hangsynth85 audit ABSENT logs 0 scratch PRESENT;
health119 audit PRESENT 15904 logs 19 scratch ABSENT;
assets108 audit PRESENT 20277 logs 8 scratch ABSENT;
phoneready17 audit PRESENT 9320 logs 6 scratch ABSENT;
push187 audit ABSENT logs 0 scratch ABSENT;
tmpimage110 audit ABSENT logs 1 scratch PRESENT;
status93 audit PRESENT 46690 logs 5 scratch ABSENT;
release89 audit PRESENT 28834 logs 5 scratch ABSENT;
hangsynth84 audit ABSENT logs 5 scratch ABSENT;
health118 audit PRESENT 16210 logs 19 scratch ABSENT;
assets107 audit PRESENT 20482 logs 8 scratch ABSENT;
photorec15 audit PRESENT 13211 logs 5 scratch ABSENT;
push186 audit PRESENT 4135 logs 2 scratch ABSENT;
tmpimage109 audit PRESENT 19353 logs 6 scratch ABSENT;
status92 audit PRESENT 45064 logs 5 scratch ABSENT;
release88 audit PRESENT 26886 logs 6 scratch ABSENT;
hangsynth83 audit ABSENT logs 6 scratch ABSENT;
health117 audit PRESENT 15971 logs 19 scratch ABSENT;
assets106 audit PRESENT 19514 logs 8 scratch ABSENT;
tmpimage108 audit PRESENT 19312 logs 6 scratch ABSENT;
tmpimage107 audit PRESENT 19726 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status94 phase-release90 phase-hangsynth85 phase-health119 phase-assets108 phase-phoneready17 phase-push187 phase-tmpimage110.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
1 of 7 briefed excl. own (status94 no dir at snapshot;
release90 no dir at snapshot;
hangsynth85 0 ACTIVE briefed ZERO depth≤2;
health119 no dir at snapshot;
assets108 no dir at snapshot;
phoneready17 no dir at snapshot;
push187 no dir at snapshot).
Own `phase-tmpimage110` excluded from counts.
Churn TMPIMAGE109 probe (05:34:45) -> this probe scan (05:36:03):
`phase-status93` 0 B, `phase-hangsynth84` 37890 B dirs gone vs
TMPIMAGE109 census;
new `phase-assets109` 3554 B,
`phase-hangsynth85` 0 B;
guard trio + ipa + muperfect unchanged;
ASSETS108 audit PRESENT at probe (20277 B, logs 8, scratch ABSENT; was PRESENT in TMPIMAGE109-read ASSETS108 lineage, snapshot-or-absent).
Churn volatile during census minutes — snapshot only.
Endprobe churn 05:36:03 -> 05:36:04: none by name;
27 dirs excl. own at census snapshot -> 27 at endprobe
(listdir only, -0 +0).

Disk watch: census-live DF_FREE_LIVE 8168878080 at probe
(census log). TMPIMAGE109 probe token 8172888064, TMPIMAGE108 probe token 8177037312, TMPIMAGE107 probe token 8185745408, TMPIMAGE106 probe token 8195440640 carried here in arithmetic.
Arithmetic: 8168878080-8172888064=-4009984
Arithmetic: 8168878080-8177037312=-8159232
Arithmetic: 8168878080-8185745408=-16867328
Arithmetic: 8168878080-8195440640=-26562560
Live free below TMPIMAGE109 probe by 4009984 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8168878080 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 27
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7618694
- NONZERO_TOTAL_BYTES_DU 1366765718
- ALL_PHASE_DU_TOTAL 1367088549
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8168878080

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-109 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage110` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status94/release90/hangsynth85/health119/assets108/phoneready17/push187 + own — present as dir at snapshot: hangsynth85 0);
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
not briefed ACTIVE this lane; phase-assets109 3554,
not briefed ACTIVE this lane (briefed assets108);
hangsynth85 briefed ACTIVE ZERO;
status94/release90/health119/assets108/phoneready17/push187 dirs gone/no dir vs briefed, assets109/hangsynth85 new vs TMPIMAGE109 census).

## Delta vs TMPIMAGE109

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE109:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE109 census snapshot: `tmp/phase-status93` 0,
`tmp/phase-hangsynth84` 37890.
New at census snapshot: `phase-assets109` 3554, `phase-hangsynth85` 0.
Phase dirs excl. own 27 -> 27 (0; -2 gone +2 new = 0).
Depth≤2 nonzero total 7653030 -> 7618694 (-34336; new +3554,
gone status93/hangsynth84 -37890,
net -34336).
Arithmetic: 3554+0=3554
Arithmetic: 0+37890=37890
Arithmetic: 3554-37890=-34336
Arithmetic: 7618694-7653030=-34336
Arithmetic: 1366765718-1366800054=-34336
Arithmetic: 1367088549-1367122885=-34336
Arithmetic: 27-27=0
Arithmetic: 5-5=0
Arithmetic: 22-22=0
Arithmetic: 11997+1668659+3554+117808+5816676=7618694
Arithmetic: 3554+430722241+929689528+117808+6232587=1366765718
Arithmetic: 1366765718+322831=1367088549
DU nonzero total 1366800054 -> 1366765718 (-34336). All-phase du
total 1367122885 -> 1367088549 (-34336). Zero count 22 -> 22
(depth≤2; gone zero status93, new zero hangsynth85, other zero unchanged).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:36:03. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets109 | 3554 | 3554 | 1 | 2026-12-12T05:36:01+02:00 | 2026-12-12T05:36:01+02:00 | ACTIVE-UNKNOWN (<24h, not briefed) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.347h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.843h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth85 | 0 | 0 | 0 | 2026-12-12T05:35:34+02:00 | 2026-12-12T05:35:34+02:00 | ACTIVE briefed (ZERO depth≤2) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.888h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.847h remaining) |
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

Briefed-ACTIVE absent dirs: tmp/phase-status94, tmp/phase-release90, tmp/phase-health119, tmp/phase-assets108, tmp/phase-phoneready17, tmp/phase-push187 no dir at snapshot scan.
Endprobe churn: none by name after census snapshot (listdir only).
ASSETS108 sibling audit PRESENT at probe (20277 B, logs 8, scratch ABSENT); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 27 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
1 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7618694 B; nonzero `du -sb` total
1366765718 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367088549 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (10.510h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.888h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.653h old); touch newest 2026-12-11T19:50:13+02:00 (9.764h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:36:03+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE109/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:36:03 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE109 tokens
(untouched vs TMPIMAGE109); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.843 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.347 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.847 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:36:03+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.843h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.347h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.847h). Live depth≤2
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
status94/release90/hangsynth85/health119/assets108/phoneready17/push187/tmpimage110/status93 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE109 hours 14.864/16.369/14.868 at
its probe, TMPIMAGE108 hours 14.882/16.386/14.885 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage110.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 27, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7618694,
NONZERO_TOTAL_BYTES_DU 1366765718, ALL_PHASE_DU_TOTAL 1367088549,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.843/16.347/14.847,
prior 14.864/16.369/14.868,
prior 14.882/16.386/14.885,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status94
tmp/phase-release90 tmp/phase-hangsynth85
tmp/phase-health119 tmp/phase-assets108
tmp/phase-phoneready17 tmp/phase-push187
tmp/phase-tmpimage110 tmp/phase-tmpimage109
tmp/phase-status93 tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets109 tmp/phase-status93 tmp/phase-hangsynth84 tmp/phase-status93
tmp/stockxbl/xbl.elf,
delta arithmetic 7618694-7653030=-34336,
1366765718-1366800054=-34336, 1367088549-1367122885=-34336,
27-27=0, 5-5=0, 22-22=0,
3554+0=3554, 0+37890=37890, 3554-37890=-34336,
8168878080, 8172888064, 8177037312, 8185745408, 8195440640,
27835, 15904, 20277, 9320, 46690, 28834, 16210, 20482, 13211, 4135, 19353, 45064, 26886, 15971, 19514, 19312, 19726, 3554, 37890, 34336, -34336, -4009984, 9.888, 9.764, 7.653, 10.510,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage110-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage110/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage110-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage110-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage110-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage110-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage110.py`,
`logs/phase-tmpimage110-*.log`.
