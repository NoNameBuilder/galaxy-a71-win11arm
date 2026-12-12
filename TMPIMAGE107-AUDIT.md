# TMPIMAGE107 audit — `tmp/phase-*` census #107 (REPORT ONLY)

Lane TMPIMAGE107. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage107/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage107-*.log`.
Harness: `scripts/test-tmpimage107.py`.

Sources read: `TMPIMAGE106-AUDIT.md` (29 dirs excl. own, 7 nonzero
7626248 B depth≤2 / 1366773272 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.944h /
drivers2 16.448h / pack10 14.948h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS105-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 22711 B,
logs 8, scratch ABSENT).
Primary evidence: `logs/phase-tmpimage107-census.log` (probe
2026-12-12T05:31:53+02:00, cutoff 2026-12-11T05:31:53+02:00;
end listdir re-check in same log 2026-12-12T05:31:55+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status92 audit ABSENT logs 1 scratch PRESENT;
release88 audit PRESENT 26886 logs 1 scratch PRESENT;
hangsynth82 audit ABSENT logs 6 scratch ABSENT;
health116 audit PRESENT 16373 logs 17 scratch PRESENT;
assets105 audit PRESENT 22711 logs 8 scratch ABSENT;
pitgate15 audit ABSENT logs 0 scratch ABSENT;
push185 audit ABSENT logs 1 scratch PRESENT;
tmpimage107 audit ABSENT logs 1 scratch PRESENT;
status91 audit PRESENT 41457 logs 5 scratch ABSENT;
release87 audit PRESENT 28775 logs 5 scratch ABSENT;
hangsynth81 audit ABSENT logs 6 scratch ABSENT;
health115 audit PRESENT 15725 logs 19 scratch ABSENT;
assets104 audit PRESENT 21771 logs 8 scratch ABSENT;
stocksess16 audit PRESENT 12951 logs 5 scratch ABSENT;
push184 audit PRESENT 4131 logs 2 scratch ABSENT;
tmpimage106 audit PRESENT 20309 logs 7 scratch ABSENT.
ACTIVE_NAMES phase-status92 phase-release88 phase-hangsynth82 phase-health116 phase-assets105 phase-pitgate15 phase-push185 phase-tmpimage107.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed excl. own (status92 0 ACTIVE briefed ZERO depth≤2;
release88 0 ACTIVE briefed ZERO depth≤2;
hangsynth82 no dir at snapshot;
health116 16377 ACTIVE briefed;
assets105 no dir at snapshot;
pitgate15 no dir at snapshot;
push185 0 ACTIVE briefed ZERO depth≤2).
Own `phase-tmpimage107` excluded from counts.
Churn TMPIMAGE106 probe (05:29:59) -> this probe scan (05:31:53):
`phase-assets105` 2495 B, `phase-hangsynth82` 2448 B,
`phase-release87` 0 B, `phase-status91` 6165 B dirs gone vs
TMPIMAGE106 census (release87 already gone at TMPIMAGE106
endprobe);
new `phase-assets106` 3008 B (not briefed ACTIVE this lane),
`phase-health116` 16377 B, `phase-push185` 0 B,
`phase-release88` 0 B, `phase-status92` 0 B;
guard trio + ipa + muperfect unchanged;
ASSETS105 audit PRESENT at probe (sibling completed, was ABSENT
at TMPIMAGE106 probe).
Churn volatile during census minutes — snapshot only.
Endprobe churn 05:31:53 -> 05:31:55: `phase-push185` gone;
30 dirs excl. own at census snapshot -> 29 at endprobe
(listdir only, -1 +0).

Disk watch: census-live DF_FREE_LIVE 8185745408 at probe
(census log). TMPIMAGE106 probe token 8195440640, TMPIMAGE105 probe token 8203653120, TMPIMAGE104 probe token 8198754304 carried here in arithmetic.
Arithmetic: 8185745408-8195440640=-9695232
Arithmetic: 8185745408-8203653120=-17907712
Arithmetic: 8185745408-8198754304=-13008896
Live free below TMPIMAGE106 probe by 9695232 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8185745408 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7634525
- NONZERO_TOTAL_BYTES_DU 1366781549
- ALL_PHASE_DU_TOTAL 1367104380
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8185745408

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-106 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage107` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status92/release88/hangsynth82/health116/assets105/pitgate15/push185 + own — present as dir at snapshot: status92 0, release88 0, health116 16377, push185 0);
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
not briefed ACTIVE this lane; phase-assets106 new this lane,
not briefed ACTIVE; assets105/hangsynth82/status91/release87 dirs gone vs TMPIMAGE106 census, assets106/health116/push185/release88/status92 new vs that census).

## Delta vs TMPIMAGE106

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE106:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE106 census snapshot: `tmp/phase-assets105` 2495,
`tmp/phase-hangsynth82` 2448, `tmp/phase-release87` 0,
`tmp/phase-status91` 6165.
New at census snapshot: `phase-assets106` 3008, `phase-health116` 16377, `phase-push185` 0, `phase-release88` 0, `phase-status92` 0.
Phase dirs excl. own 29 -> 30 (+1; -4 gone +5 new = +1).
Depth≤2 nonzero total 7626248 -> 7634525 (+8277; new +19385,
gone assets105/hangsynth82/release87/status91 -11108,
net +8277).
Arithmetic: 3008+16377+0+0+0=19385
Arithmetic: 2495+2448+0+6165=11108
Arithmetic: 19385-11108=8277
Arithmetic: 7634525-7626248=8277
Arithmetic: 1366781549-1366773272=8277
Arithmetic: 1367104380-1367096103=8277
Arithmetic: 30-29=1
Arithmetic: 6-7=-1
Arithmetic: 24-22=2
Arithmetic: 3008+11997+1668659+16377+117808+5816676=7634525
Arithmetic: 3008+430722241+929689528+16377+117808+6232587=1366781549
Arithmetic: 1366781549+322831=1367104380
DU nonzero total 1366773272 -> 1366781549 (+8277). All-phase du
total 1367096103 -> 1367104380 (+8277). Zero count 22 -> 24
(depth≤2; gone zero release87, new zero push185/release88/status92, other zero unchanged).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:31:53. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets106 | 3008 | 3008 | 1 | 2026-12-12T05:31:31+02:00 | 2026-12-12T05:31:31+02:00 | ACTIVE-UNKNOWN (<24h, not briefed ACTIVE) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.416h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.912h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health116 | 16377 | 16377 | 1 | 2026-12-12T05:31:54+02:00 | 2026-12-12T05:31:54+02:00 | ACTIVE briefed |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.818h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.916h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push185 | 0 | 0 | 0 | 2026-12-12T05:31:35+02:00 | 2026-12-12T05:31:35+02:00 | ACTIVE briefed (ZERO depth≤2; gone at endprobe) |
| tmp/phase-release88 | 0 | 0 | 0 | 2026-12-12T05:31:11+02:00 | 2026-12-12T05:31:11+02:00 | ACTIVE briefed (ZERO depth≤2) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status92 | 0 | 0 | 0 | 2026-12-12T05:31:05+02:00 | 2026-12-12T05:31:05+02:00 | ACTIVE briefed (ZERO depth≤2) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs: tmp/phase-hangsynth82, tmp/phase-assets105, tmp/phase-pitgate15 no dir at snapshot scan.
Endprobe churn: tmp/phase-push185 gone after census snapshot (not removed here; sibling lane cleaned).
ASSETS105 sibling audit PRESENT at probe (22711 B, logs 8, scratch ABSENT); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
4 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7634525 B; nonzero `du -sb` total
1366781549 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367104380 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.818h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.584h old); touch newest 2026-12-11T19:50:13+02:00 (9.694h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:31:53+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE106/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:31:53 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE106 tokens
(untouched vs TMPIMAGE106); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.912 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.416 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.916 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:31:53+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.912h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.416h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.916h). Live depth≤2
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
status92/release88/hangsynth82/health116/assets105/pitgate15/push185/tmpimage107/status91 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE106 hours 14.944/16.448/14.948 at
its probe, TMPIMAGE105 hours 14.974/16.478/14.978 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage107.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7634525,
NONZERO_TOTAL_BYTES_DU 1366781549, ALL_PHASE_DU_TOTAL 1367104380,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.912/16.416/14.916,
prior 14.944/16.448/14.948,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status92
tmp/phase-release88 tmp/phase-hangsynth82
tmp/phase-health116 tmp/phase-assets105
tmp/phase-pitgate15 tmp/phase-push185
tmp/phase-tmpimage107 tmp/phase-tmpimage106
tmp/phase-status91 tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets106 tmp/phase-assets105 tmp/phase-hangsynth82 tmp/phase-status91
tmp/stockxbl/xbl.elf,
delta arithmetic 7634525-7626248=8277,
1366781549-1366773272=8277, 1367104380-1367096103=8277,
30-29=1, 6-7=-1, 24-22=2,
3008+16377+0+0+0=19385, 2495+2448+0+6165=11108, 19385-11108=8277,
8185745408, 8195440640, 8203653120, 8198754304,
41457, 28775, 16373, 22711, 15725, 12951, 4131, 20309, 26886, 3008, 16377, 2495, 2448, 6165, 19385, 11108, 8277, 9.818, 9.694, 7.584,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage107-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage107/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage107-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage107-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage107-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage107-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage107.py`,
`logs/phase-tmpimage107-*.log`.
