# TMPIMAGE108 audit — `tmp/phase-*` census #108 (REPORT ONLY)

Lane TMPIMAGE108. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage108/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage108-*.log`.
Harness: `scripts/test-tmpimage108.py`.

Sources read: `TMPIMAGE107-AUDIT.md` (30 dirs excl. own, 6 nonzero
7634525 B depth≤2 / 1366781549 B du at its snapshot, 24 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.912h /
drivers2 16.416h / pack10 14.916h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS107-AUDIT.md` sibling
snapshot-or-absent (ABSENT at census probe below, logs 3,
scratch PRESENT).
Primary evidence: `logs/phase-tmpimage108-census.log` (probe
2026-12-12T05:33:43+02:00, cutoff 2026-12-11T05:33:43+02:00;
end listdir re-check in same log 2026-12-12T05:33:44+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status92 audit PRESENT 45064 logs 5 scratch ABSENT;
release89 audit PRESENT 28834 logs 0 scratch ABSENT;
hangsynth83 audit ABSENT logs 6 scratch ABSENT;
health117 audit PRESENT 15971 logs 16 scratch PRESENT;
assets107 audit ABSENT logs 3 scratch PRESENT;
devsess17 audit PRESENT 16921 logs 3 scratch ABSENT;
push186 audit ABSENT logs 0 scratch PRESENT;
tmpimage108 audit ABSENT logs 1 scratch PRESENT;
status91 audit PRESENT 41457 logs 5 scratch ABSENT;
release88 audit PRESENT 26886 logs 6 scratch ABSENT;
hangsynth82 audit ABSENT logs 6 scratch ABSENT;
health116 audit PRESENT 16387 logs 18 scratch ABSENT;
assets106 audit PRESENT 19514 logs 8 scratch ABSENT;
devsess16 audit PRESENT 19898 logs 6 scratch ABSENT;
push185 audit PRESENT 4280 logs 2 scratch ABSENT;
tmpimage107 audit PRESENT 19726 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status92 phase-release89 phase-hangsynth83 phase-health117 phase-assets107 phase-devsess17 phase-push186 phase-tmpimage108.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed excl. own (status92 no dir at snapshot;
release89 no dir at snapshot;
hangsynth83 no dir at snapshot;
health117 0 ACTIVE briefed ZERO depth≤2;
assets107 3142 ACTIVE briefed;
devsess17 no dir at snapshot;
push186 2477 ACTIVE briefed).
Own `phase-tmpimage108` excluded from counts.
Churn TMPIMAGE107 probe (05:31:53) -> this probe scan (05:33:43):
`phase-assets106` 3008 B, `phase-health116` 16377 B,
`phase-push185` 0 B, `phase-release88` 0 B,
`phase-status92` 0 B dirs gone vs
TMPIMAGE107 census (push185 already gone at TMPIMAGE107
endprobe);
new `phase-assets107` 3142 B,
`phase-health117` 0 B, `phase-push186` 2477 B;
guard trio + ipa + muperfect unchanged;
ASSETS107 audit ABSENT at probe (sibling in-flight, was not
present in prior census naming either).
Churn volatile during census minutes — snapshot only.
Endprobe churn 05:33:43 -> 05:33:44: none by name;
28 dirs excl. own at census snapshot -> 28 at endprobe
(listdir only, -0 +0).

Disk watch: census-live DF_FREE_LIVE 8177037312 at probe
(census log). TMPIMAGE107 probe token 8185745408, TMPIMAGE106 probe token 8195440640, TMPIMAGE105 probe token 8203653120 carried here in arithmetic.
Arithmetic: 8177037312-8185745408=-8708096
Arithmetic: 8177037312-8195440640=-18403328
Arithmetic: 8177037312-8203653120=-26615808
Live free below TMPIMAGE107 probe by 8708096 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8177037312 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7620759
- NONZERO_TOTAL_BYTES_DU 1366767783
- ALL_PHASE_DU_TOTAL 1367090614
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8177037312

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-107 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage108` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status92/release89/hangsynth83/health117/assets107/devsess17/push186 + own — present as dir at snapshot: health117 0, assets107 3142, push186 2477);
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
not briefed ACTIVE this lane; phase-health117 0 briefed ACTIVE ZERO;
assets107/push186 briefed ACTIVE; status92/release89/hangsynth83/devsess17 dirs gone/no dir vs TMPIMAGE107 census, assets107/health117/push186 new vs that census).

## Delta vs TMPIMAGE107

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE107:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE107 census snapshot: `tmp/phase-assets106` 3008,
`tmp/phase-health116` 16377, `tmp/phase-push185` 0,
`tmp/phase-release88` 0, `tmp/phase-status92` 0.
New at census snapshot: `phase-assets107` 3142, `phase-health117` 0, `phase-push186` 2477.
Phase dirs excl. own 30 -> 28 (-2; -5 gone +3 new = -2).
Depth≤2 nonzero total 7634525 -> 7620759 (-13766; new +5619,
gone assets106/health116/push185/release88/status92 -19385,
net -13766).
Arithmetic: 3142+0+2477=5619
Arithmetic: 3008+16377+0+0+0=19385
Arithmetic: 5619-19385=-13766
Arithmetic: 7620759-7634525=-13766
Arithmetic: 1366767783-1366781549=-13766
Arithmetic: 1367090614-1367104380=-13766
Arithmetic: 28-30=-2
Arithmetic: 6-6=0
Arithmetic: 22-24=-2
Arithmetic: 3142+11997+1668659+117808+5816676+2477=7620759
Arithmetic: 3142+430722241+929689528+117808+6232587+2477=1366767783
Arithmetic: 1366767783+322831=1367090614
DU nonzero total 1366781549 -> 1366767783 (-13766). All-phase du
total 1367104380 -> 1367090614 (-13766). Zero count 24 -> 22
(depth≤2; gone zero push185/release88/status92, new zero health117, other zero unchanged).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:33:43. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets107 | 3142 | 3142 | 1 | 2026-12-12T05:32:44+02:00 | 2026-12-12T05:32:55+02:00 | ACTIVE briefed |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.386h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.882h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health117 | 0 | 0 | 0 | 2026-12-12T05:32:52+02:00 | 2026-12-12T05:32:52+02:00 | ACTIVE briefed (ZERO depth≤2) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.849h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.885h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push186 | 2477 | 2477 | 6 | 2026-12-12T05:33:39+02:00 | 2026-12-12T05:33:39+02:00 | ACTIVE briefed |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs: tmp/phase-status92, tmp/phase-release89, tmp/phase-hangsynth83, tmp/phase-devsess17 no dir at snapshot scan.
Endprobe churn: none by name after census snapshot (listdir only).
ASSETS107 sibling audit ABSENT at probe (logs 3, scratch PRESENT); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
3 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7620759 B; nonzero `du -sb` total
1366767783 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367090614 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.849h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.614h old); touch newest 2026-12-11T19:50:13+02:00 (9.725h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:33:43+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE107/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:33:43 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE107 tokens
(untouched vs TMPIMAGE107); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.882 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.386 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.885 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:33:43+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.882h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.386h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.885h). Live depth≤2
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
status92/release89/hangsynth83/health117/assets107/devsess17/push186/tmpimage108/status91 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE107 hours 14.912/16.416/14.916 at
its probe, TMPIMAGE106 hours 14.944/16.448/14.948 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage108.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7620759,
NONZERO_TOTAL_BYTES_DU 1366767783, ALL_PHASE_DU_TOTAL 1367090614,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.882/16.386/14.885,
prior 14.912/16.416/14.916,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status92
tmp/phase-release89 tmp/phase-hangsynth83
tmp/phase-health117 tmp/phase-assets107
tmp/phase-devsess17 tmp/phase-push186
tmp/phase-tmpimage108 tmp/phase-tmpimage107
tmp/phase-status91 tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets106 tmp/phase-assets107 tmp/phase-hangsynth83 tmp/phase-status91
tmp/stockxbl/xbl.elf,
delta arithmetic 7620759-7634525=-13766,
1366767783-1366781549=-13766, 1367090614-1367104380=-13766,
28-30=-2, 6-6=0, 22-24=-2,
3142+0+2477=5619, 3008+16377+0+0+0=19385, 5619-19385=-13766,
8177037312, 8185745408, 8195440640, 8203653120,
45064, 28834, 15971, 16921, 41457, 26886, 16387, 19514, 19898, 4280, 19726, 3142, 2477, 3008, 16377, 5619, 19385, -13766, 9.849, 9.725, 7.614,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage108-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage108/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage108-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage108-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage108-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage108-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage108.py`,
`logs/phase-tmpimage108-*.log`.
