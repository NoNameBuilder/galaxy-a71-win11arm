# TMPIMAGE152 audit — `tmp/phase-*` census #152 (REPORT ONLY)

Lane TMPIMAGE152. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage152/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage152-*.log`.
Harness: `scripts/test-tmpimage152.py`.

Sources read: `TMPIMAGE151-AUDIT.md` (28 dirs excl. own, 5 nonzero
7615181 B depth≤2 / 1366762205 B du, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 13.590h /
drivers2 15.094h / pack10 13.594h remaining then at
2026-12-12T06:51:12+02:00, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS147-AUDIT.md` sibling
snapshot-or-absent (PRESENT 42790 B at probe and at endprobe this lane,
logs 8, scratch ABSENT at census snapshot; see below).
Primary evidence: `logs/phase-tmpimage152-census.log` (probe
2026-12-12T06:52:43+02:00, cutoff 2026-12-11T06:52:43+02:00;
end listdir re-check in same log 2026-12-12T06:52:44+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status124 audit ABSENT logs 1 scratch PRESENT;
release125 audit PRESENT 28731 logs 0 scratch ABSENT;
hangsynth113 audit ABSENT logs 0 scratch ABSENT;
shafix76 audit ABSENT logs 8 scratch PRESENT;
assets147 audit PRESENT 42790 logs 8 scratch ABSENT;
photorec23 audit PRESENT 12001 logs 6 scratch ABSENT;
push214 audit ABSENT logs 1 scratch PRESENT;
tmpimage152 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status124 phase-release125 phase-hangsynth113 phase-shafix76 phase-assets147 phase-photorec23 phase-push214 phase-tmpimage152.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed excl. own (status124 present 6006 B, shafix76 present 0 B, push214 present 22891 B; release125 no dir at snapshot, hangsynth113 no dir at snapshot, assets147 no dir at snapshot, photorec23 no dir at snapshot).
Own `phase-tmpimage152` excluded from counts.
Churn TMPIMAGE151 probe (06:51:12) -> this probe scan (06:52:43):
`phase-shafix76`, `phase-status124` dirs new at census snapshot vs TMPIMAGE151 census;
`phase-devsess25`, `phase-hangsynth112` gone vs TMPIMAGE151 census scan;
`phase-push214` present in both, grew 41 -> 22891 B;
guard trio + ipa + muperfect unchanged;
ASSETS147 audit PRESENT 42790 at probe (logs 8, scratch ABSENT) and at endprobe (logs 8, scratch ABSENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:52:43 -> 06:52:44: none (28 -> 28 excl. own, listdir only, no new/gone);
sibling snapshots unchanged at probe vs endprobe except release125 logs 0 -> 1 (audit/scratch identical).

Disk watch: census-live DF_FREE_LIVE 7922634752 at probe
(census log). TMPIMAGE151 probe token 7930617856, TMPIMAGE150 probe token 7932739584, TMPIMAGE149 probe token 7938396160, TMPIMAGE148 probe token 7947882496, TMPIMAGE147 probe token 7954300928, TMPIMAGE146 probe token 7961772032, TMPIMAGE145 probe token 7967043584, TMPIMAGE144 probe token 7968624640, TMPIMAGE143 probe token 7971840000, TMPIMAGE142 probe token 7979261952, TMPIMAGE141 probe token 7990595584, TMPIMAGE140 probe token 7992934400 carried here in arithmetic.
Arithmetic: 7922634752-7930617856=-7983104
Arithmetic: 7922634752-7932739584=-10104832
Arithmetic: 7922634752-7938396160=-15761408
Arithmetic: 7922634752-7947882496=-25247744
Arithmetic: 7922634752-7954300928=-31666176
Arithmetic: 7922634752-7961772032=-39137280
Arithmetic: 7922634752-7967043584=-44408832
Arithmetic: 7922634752-7968624640=-45989888
Arithmetic: 7922634752-7971840000=-49205248
Arithmetic: 7922634752-7979261952=-56627200
Arithmetic: 7922634752-7990595584=-67960832
Arithmetic: 7922634752-7992934400=-70299648
Live free vs TMPIMAGE151 probe by -7983104 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7922634752 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7644037
- NONZERO_TOTAL_BYTES_DU 1366791061
- ALL_PHASE_DU_TOTAL 1367113892
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7922634752

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-151 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage152` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status124/release125/hangsynth113/shafix76/assets147/photorec23/push214 + own — status124/shafix76/push214 present scratch);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-status124 briefed ACTIVE and present; phase-shafix76 briefed ACTIVE and present; phase-push214 briefed ACTIVE and present; phase-release125 briefed ACTIVE but no dir at snapshot; phase-hangsynth113 briefed ACTIVE but no dir at snapshot; phase-assets147 briefed ACTIVE but no dir at snapshot; phase-photorec23 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE151

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE151:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE151 census scan: `phase-devsess25`, `phase-hangsynth112`.
New at census snapshot scan: `phase-shafix76`, `phase-status124`.
Changed: `phase-push214` 41 -> 22891 (+22850).
Phase dirs excl. own 28 -> 28 (+0; +2 new -2 gone = +0; scan snapshot 28, endprobe 28).
Depth≤2 nonzero total 7615181 -> 7644037 (+28856; gone nonzero -0,
new nonzero +6006 (phase-status124 6006, plus zero shafix76),
push214 delta +22850,
guard/ipa/muperfect delta 0,
net +28856).
Arithmetic: 7644037-7615181=28856
Arithmetic: 1366791061-1366762205=28856
Arithmetic: 1367113892-1367085036=28856
Arithmetic: 28-28=0
Arithmetic: 6-5=1
Arithmetic: 22-23=-1
Arithmetic: 22891-41=22850
Arithmetic: 6006+22850=28856
Arithmetic: 7615181+6006=7621187
Arithmetic: 7621187+22850=7644037
Arithmetic: 6006+11997+1668659+117808+5816676+22891=7644037
Arithmetic: 6006+430722241+929689528+117808+6232587+22891=1366791061
Arithmetic: 1366791061+322831=1367113892
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 7497332+117808=7615140
Arithmetic: 7615140+22891=7638031
Arithmetic: 7638031+6006=7644037
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+22891=1366785055
Arithmetic: 1366785055+6006=1366791061
DU nonzero total 1366762205 -> 1366791061 (+28856). All-phase du
total 1367085036 -> 1367113892 (+28856). Zero count 23 -> 22
(depth≤2; gone zero devsess25/hangsynth112, new zero shafix76, new nonzero status124, push214 already nonzero).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS147 audit PRESENT 42790 B at probe and endprobe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:52:43. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.069h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.565h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.166h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.569h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push214 | 22891 | 22891 | 3 | 2026-12-12T06:52:35+02:00 | 2026-12-12T06:52:35+02:00 | ACTIVE briefed (<24h, 0.002h; grew 41->22891) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-shafix76 | 0 | 0 | 0 | 2026-12-12T06:51:55+02:00 | 2026-12-12T06:51:55+02:00 | ZERO (ACTIVE briefed <24h, 0.013h; new) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status124 | 6006 | 6006 | 1 | 2026-12-12T06:52:11+02:00 | 2026-12-12T06:52:11+02:00 | ACTIVE briefed (<24h, 0.009h; new) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release125 no dir at snapshot scan; tmp/phase-hangsynth113 no dir at snapshot scan; tmp/phase-assets147 no dir at snapshot scan; tmp/phase-photorec23 no dir at snapshot scan.
Endprobe churn: none 28 -> 28 excl. own (listdir only); sibling snapshots identical probe vs endprobe except release125 logs 0 -> 1.
ASSETS147 sibling audit PRESENT 42790 B at probe and at endprobe (logs 8, scratch ABSENT at both); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
3 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7644037 B; nonzero `du -sb` total
1366791061 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367113892 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.788h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.166h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.931h old); touch newest 2026-12-11T19:50:13+02:00 (11.042h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:52:43+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE151/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T06:52:43+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE151 tokens
(untouched vs TMPIMAGE151); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.565 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.069 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.569 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:52:43+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.565h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 15.069h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.569h remaining). Live depth≤2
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
status124/release125/hangsynth113/shafix76/assets147/photorec23/push214/tmpimage152 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE151 hours 13.590/15.094/13.594 at
its probe, TMPIMAGE150 hours 13.616/15.120/13.620, TMPIMAGE149 hours 13.636/15.140/13.640, TMPIMAGE148 hours 13.663/15.167/13.667, TMPIMAGE147 hours 13.691/15.196/13.695, TMPIMAGE146 hours 13.714/15.218/13.718, TMPIMAGE145 hours 13.739/15.243/13.742, TMPIMAGE144 hours 13.761/15.266/13.765, TMPIMAGE143 hours 13.784/15.289/13.788, TMPIMAGE142 hours 13.812/15.316/13.816 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage152.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7644037,
NONZERO_TOTAL_BYTES_DU 1366791061, ALL_PHASE_DU_TOTAL 1367113892,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.565/15.069/13.569,
prior 13.590/15.094/13.594,
prior 13.616/15.120/13.620,
prior 13.636/15.140/13.640,
prior 13.663/15.167/13.667,
prior 13.691/15.196/13.695,
prior 13.714/15.218/13.718,
prior 13.739/15.243/13.742,
prior 13.761/15.266/13.765,
prior 13.784/15.289/13.788,
prior 13.812/15.316/13.816,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status124
tmp/phase-release125 tmp/phase-hangsynth113
tmp/phase-shafix76 tmp/phase-assets147
tmp/phase-photorec23 tmp/phase-push214
tmp/phase-tmpimage152
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-push212,
tmp/stockxbl/xbl.elf,
delta arithmetic 7644037-7615181=28856,
1366791061-1366762205=28856, 1367113892-1367085036=28856,
28-28=0, 6-5=1, 22-23=-1,
7922634752, 7930617856, 7932739584, 7938396160, 7947882496, 7954300928, 7961772032, 7967043584, 7968624640, 7971840000, 7979261952, 7990595584, 7992934400,
28856, 22850, 6006, -7983104, -10104832, -15761408, -25247744, -31666176, -39137280, -44408832, -45989888, -49205248, -56627200, -67960832, -70299648, 11.166, 11.042, 8.931, 11.788,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage152-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage152/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage152-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage152-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage152-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage152-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage152.py`,
`logs/phase-tmpimage152-*.log`.
