# TMPIMAGE149 audit — `tmp/phase-*` census #149 (REPORT ONLY)

Lane TMPIMAGE149. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage149/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage149-*.log`.
Harness: `scripts/test-tmpimage149.py`.

Sources read: `TMPIMAGE148-AUDIT.md` (29 dirs excl. own, 7 nonzero
7628191 B depth≤2 / 1366775215 B du, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 13.663h /
drivers2 15.167h / pack10 13.667h remaining then at
2026-12-12T06:46:50+02:00, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS145-AUDIT.md` sibling
snapshot-or-absent (PRESENT 42643 B at probe and at endprobe this lane,
see below; was ABSENT at pre-census ls minutes earlier).
Primary evidence: `logs/phase-tmpimage149-census.log` (probe
2026-12-12T06:48:26+02:00, cutoff 2026-12-11T06:48:26+02:00;
end listdir re-check in same log 2026-12-12T06:48:27+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status122 audit ABSENT logs 1 scratch PRESENT;
release123 audit ABSENT logs 1 scratch PRESENT;
hangsynth111 audit ABSENT logs 1 scratch ABSENT;
health148 audit PRESENT 17660 logs 17 scratch PRESENT;
assets145 audit PRESENT 42643 logs 5 scratch PRESENT;
stocksess25 audit PRESENT 11644 logs 5 scratch ABSENT;
push212 audit PRESENT 4557 logs 4 scratch ABSENT;
push211 audit PRESENT 4612 logs 3 scratch ABSENT;
tmpimage148 audit PRESENT 21103 logs 6 scratch ABSENT;
tmpimage149 audit ABSENT logs 1 scratch PRESENT;
PUSH_VARIANT_LIVE PUSH212;
ACTIVE_NAMES phase-status122 phase-release123 phase-health148 phase-assets145 phase-tmpimage149.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed excl. own (assets145 present 22070 B, health148 present 0 B, release123 present 0 B, status122 present 0 B; hangsynth111 no dir at snapshot, stocksess25 no dir at snapshot, push212 no dir at snapshot, push212 is live variant).
Own `phase-tmpimage149` excluded from counts.
Churn TMPIMAGE148 probe (06:46:50) -> this probe scan (06:48:26):
`phase-assets145`, `phase-health148`, `phase-release123`, `phase-status122` dirs new at census snapshot vs TMPIMAGE148 census;
`phase-assets144`, `phase-health147`, `phase-release122`, `phase-status121` gone vs TMPIMAGE148 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS145 audit PRESENT 42643 at probe (logs 5, scratch PRESENT) and at endprobe (logs 5, scratch PRESENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:48:26 -> 06:48:27: `phase-stockready27` new during census (29 -> 30 excl. own, listdir only, dir mtime 2026-12-12T06:48:26+02:00, no size collected);
sibling snapshots unchanged at probe vs endprobe (identical sizes/log counts).

Disk watch: census-live DF_FREE_LIVE 7938396160 at probe
(census log). TMPIMAGE148 probe token 7947882496, TMPIMAGE147 probe token 7954300928, TMPIMAGE146 probe token 7961772032, TMPIMAGE145 probe token 7967043584, TMPIMAGE144 probe token 7968624640, TMPIMAGE143 probe token 7971840000, TMPIMAGE142 probe token 7979261952, TMPIMAGE141 probe token 7990595584, TMPIMAGE140 probe token 7992934400 carried here in arithmetic.
Arithmetic: 7938396160-7947882496=-9486336
Arithmetic: 7938396160-7954300928=-15904768
Arithmetic: 7938396160-7961772032=-23375872
Arithmetic: 7938396160-7967043584=-28647424
Arithmetic: 7938396160-7968624640=-30228480
Arithmetic: 7938396160-7971840000=-33443840
Arithmetic: 7938396160-7979261952=-40865792
Arithmetic: 7938396160-7990595584=-52199424
Arithmetic: 7938396160-7992934400=-54538240
Live free vs TMPIMAGE148 probe by -9486336 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7938396160 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7637210
- NONZERO_TOTAL_BYTES_DU 1366784234
- ALL_PHASE_DU_TOTAL 1367107065
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7938396160

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-148 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage149` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status122/release123/hangsynth111/health148/assets145/stocksess25/push212 + own — assets145/health148/release123/status122 present scratch, live variant push212 when push211 probed for comparison);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-assets145/health148/release123/status122 briefed ACTIVE and present; phase-hangsynth111 briefed ACTIVE but no dir at snapshot; phase-stocksess25 briefed ACTIVE but no dir at snapshot; phase-push212 briefed ACTIVE but no dir at snapshot; phase-stockready27 new at endprobe only, not in snapshot table).

## Delta vs TMPIMAGE148

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE148:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE148 census scan: `phase-assets144`, `phase-health147`, `phase-release122`, `phase-status121`.
New at census snapshot scan: `phase-assets145`, `phase-health148`, `phase-release123`, `phase-status122`.
Phase dirs excl. own 29 -> 29 (0; +4 new -4 gone = 0; scan snapshot 29, endprobe 30 with stockready27 new during census).
Depth≤2 nonzero total 7628191 -> 7637210 (+9019; gone nonzero -13051,
new nonzero +22070 (phase-assets145 22070, plus zero health148/release123/status122),
guard/ipa/muperfect delta 0,
net +9019).
Arithmetic: 7637210-7628191=9019
Arithmetic: 1366784234-1366775215=9019
Arithmetic: 1367107065-1367098046=9019
Arithmetic: 29-29=0
Arithmetic: 5-7=-2
Arithmetic: 24-22=2
Arithmetic: 3039+4505+5507=13051
Arithmetic: 22070-13051=9019
Arithmetic: 7628191-13051=7615140
Arithmetic: 7615140+22070=7637210
Arithmetic: 22070+11997+1668659+117808+5816676=7637210
Arithmetic: 22070+430722241+929689528+117808+6232587=1366784234
Arithmetic: 1366784234+322831=1367107065
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 7497332+117808=7615140
Arithmetic: 7615140+22070=7637210
Arithmetic: 1366644356+117808=1366762164
DU nonzero total 1366775215 -> 1366784234 (+9019). All-phase du
total 1367098046 -> 1367107065 (+9019). Zero count 22 -> 24
(depth≤2; gone zero health147, new zero health148/release123/status122, new nonzero assets145, gone nonzero assets144/release122/status121).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS145 audit PRESENT 42643 at probe and endprobe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:48:26. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets145 | 22070 | 22070 | 2 | 2026-12-12T06:48:26+02:00 | 2026-12-12T06:48:26+02:00 | ACTIVE (briefed, 0.000h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.140h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.636h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health148 | 0 | 0 | 0 | 2026-12-12T06:47:47+02:00 | 2026-12-12T06:47:47+02:00 | ZERO (ACTIVE briefed <24h, 0.011h; new) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.094h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.640h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-release123 | 0 | 0 | 0 | 2026-12-12T06:48:12+02:00 | 2026-12-12T06:48:12+02:00 | ZERO (ACTIVE briefed <24h, 0.004h; new) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status122 | 0 | 0 | 0 | 2026-12-12T06:48:00+02:00 | 2026-12-12T06:48:00+02:00 | ZERO (ACTIVE briefed <24h, 0.007h; new) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth111 no dir at snapshot scan; tmp/phase-stocksess25 no dir at snapshot scan; tmp/phase-push212 no dir at snapshot scan (live variant PUSH212, push211 probed scratch ABSENT).
Endprobe churn: phase-stockready27 new 29 -> 30 excl. own (listdir only, mtime 2026-12-12T06:48:26+02:00); sibling snapshots identical probe vs endprobe.
ASSETS145 sibling audit PRESENT 42643 at probe and at endprobe (logs 5, scratch PRESENT at both); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
4 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7637210 B; nonzero `du -sb` total
1366784234 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367107065 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.717h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.094h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.859h old); touch newest 2026-12-11T19:50:13+02:00 (10.970h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:48:26+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE148/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T06:48:26+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE148 tokens
(untouched vs TMPIMAGE148); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.636 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.140 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.640 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:48:26+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.636h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 15.140h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.640h remaining). Live depth≤2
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
status122/release123/hangsynth111/health148/assets145/stocksess25/push212/tmpimage149 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE148 hours 13.663/15.167/13.667 at
its probe, TMPIMAGE147 hours 13.691/15.196/13.695, TMPIMAGE146 hours 13.714/15.218/13.718, TMPIMAGE145 hours 13.739/15.243/13.742, TMPIMAGE144 hours 13.761/15.266/13.765, TMPIMAGE143 hours 13.784/15.289/13.788, TMPIMAGE142 hours 13.812/15.316/13.816 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage149.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7637210,
NONZERO_TOTAL_BYTES_DU 1366784234, ALL_PHASE_DU_TOTAL 1367107065,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.636/15.140/13.640,
prior 13.663/15.167/13.667,
prior 13.691/15.196/13.695,
prior 13.714/15.218/13.718,
prior 13.739/15.243/13.742,
prior 13.761/15.266/13.765,
prior 13.784/15.289/13.788,
prior 13.812/15.316/13.816,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status122
tmp/phase-release123 tmp/phase-hangsynth111
tmp/phase-health148 tmp/phase-assets145
tmp/phase-stocksess25 tmp/phase-push212
tmp/phase-tmpimage149
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-stockready27 tmp/phase-push211,
tmp/stockxbl/xbl.elf,
delta arithmetic 7637210-7628191=9019,
1366784234-1366775215=9019, 1367107065-1367098046=9019,
29-29=0, 5-7=-2, 24-22=2,
7938396160, 7947882496, 7954300928, 7961772032, 7967043584, 7968624640, 7971840000, 7979261952, 7990595584, 7992934400,
9019, 13051, 22070, 3039, 4505, 5507, 7615140, -9486336, -15904768, -23375872, -28647424, -30228480, -33443840, -40865792, -52199424, -54538240, 11.094, 10.970, 8.859, 11.717,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage149-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage149/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage149-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage149-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage149-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage149-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage149.py`,
`logs/phase-tmpimage149-*.log`.
