# TMPIMAGE194 audit — `tmp/phase-*` census #194 (REPORT ONLY)

Lane TMPIMAGE194. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage194/` (census script, removed
at end, verified absent; project scratch ABSENT at endprobe).
Logs: `logs/phase-tmpimage194-*.log`.
Harness: `scripts/test-tmpimage194.py`.

Sources read: `TMPIMAGE193-AUDIT.md` (30 dirs excl. own, 7 nonzero
7671026 B depth≤2 / 1366818050 B du, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 12.354h /
drivers2 13.858h / pack10 12.358h remaining then at
2026-12-12T08:05:20+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS187-AUDIT.md` sibling
snapshot-or-absent (PRESENT at probe 24829 B, logs 9, scratch ABSENT, PRESENT at endprobe 24829 B, logs 9; see below).
Primary evidence: `logs/phase-tmpimage194-census.log` (probe
 2026-12-12T08:07:14+02:00, cutoff 2026-12-11T08:07:14+02:00;
 end listdir re-check in same log 2026-12-12T08:07:15+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status150 audit ABSENT logs 0 scratch PRESENT;
release162 audit PRESENT 29802 logs 5 scratch ABSENT;
hangsynth137 audit ABSENT logs 4 scratch ABSENT;
health181 audit PRESENT 19854 logs 19 scratch ABSENT;
assets187 audit PRESENT 24829 logs 9 scratch ABSENT;
devsess33 audit ABSENT logs 2 scratch ABSENT;
push242 audit PRESENT 4395 logs 4 scratch ABSENT;
tmpimage194 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-assets187 phase-devsess33 phase-hangsynth137 phase-health181 phase-push242 phase-release162 phase-status150 phase-tmpimage194.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 1 of 7 briefed slots excl. own (status150 present; release162/hangsynth137/health181/assets187/devsess33/push242 no dir at snapshot).
Own `phase-tmpimage194` excluded from counts.
Churn TMPIMAGE193 probe (08:05:20) -> this probe scan (08:07:14):
`phase-hangsynth137`, `phase-health180`, `phase-push242`, `phase-status149` dirs gone vs TMPIMAGE193 census;
`phase-hangsynth138`, `phase-status150` dirs new at census snapshot vs TMPIMAGE193 census;
guard trio + ipa + muperfect unchanged;
ASSETS187 audit PRESENT at probe (24829 B, logs 9, scratch ABSENT) and at endprobe (24829 B, logs 9, scratch ABSENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 08:07:14 -> 08:07:15: dir list unchanged (28 -> 28 excl. own, listdir only, no new/gone);
sibling snapshots probe vs endprobe NOT identical (SIBLING_IDENTICAL False in census log logic: devsess33 audit ABSENT->PRESENT 19296 logs 2, status150 logs 0->1; others same).
Endprobe siblings: status150 ABSENT logs 1; release162 PRESENT 29802 logs 5; hangsynth137 ABSENT logs 4; health181 PRESENT 19854 logs 19; assets187 PRESENT 24829 logs 9; devsess33 PRESENT 19296 logs 2; push242 PRESENT 4395 logs 4; tmpimage194 ABSENT logs 1.

Disk watch: census-live DF_FREE_LIVE 7668420608 at probe
(census log). TMPIMAGE193 probe token 7670980608, TMPIMAGE192 probe token 7678676992, TMPIMAGE191 probe token 7659601920, TMPIMAGE190 probe token 7688757248, TMPIMAGE189 probe token 7702106112, TMPIMAGE188 probe token 7712190464, TMPIMAGE187 probe token 7719309312, TMPIMAGE186 probe token 7721402368, TMPIMAGE185 probe token 7729848320, TMPIMAGE184 probe token 7729963008, TMPIMAGE183 probe token 7738093568, TMPIMAGE182 probe token 7739711488, TMPIMAGE181 probe token 7757783040, TMPIMAGE180 probe token 7763193856 carried here in arithmetic.
Arithmetic: 7668420608-7670980608=-2560000
Arithmetic: 7668420608-7678676992=-10256384
Arithmetic: 7668420608-7659601920=8818688
Arithmetic: 7668420608-7688757248=-20336640
Arithmetic: 7668420608-7702106112=-33685504
Arithmetic: 7668420608-7712190464=-43769856
Arithmetic: 7668420608-7719309312=-50888704
Arithmetic: 7668420608-7721402368=-52981760
Arithmetic: 7668420608-7729848320=-61427712
Arithmetic: 7668420608-7729963008=-61542400
Arithmetic: 7668420608-7738093568=-69672960
Arithmetic: 7668420608-7739711488=-71290880
Arithmetic: 7668420608-7757783040=-89362432
Arithmetic: 7668420608-7763193856=-94773248
Live free vs TMPIMAGE193 probe by -2560000 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7668420608 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7615140
- NONZERO_TOTAL_BYTES_DU 1366762164
- ALL_PHASE_DU_TOTAL 1367084995
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7668420608

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-193 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2, and briefed present status150 zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage194` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status150/release162/hangsynth137/health181/assets187/devsess33/push242 + own — status150 present, release162/hangsynth137/health181/assets187/devsess33/push242 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-hangsynth138).

## Delta vs TMPIMAGE193

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE193:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE193 census scan: `phase-hangsynth137`, `phase-health180`, `phase-push242`, `phase-status149`.
New at census snapshot scan: `phase-hangsynth138`, `phase-status150`.
Changed continuing: guard/ipa/muperfect delta 0; no continuing nonzero dir size changed.
Phase dirs excl. own 30 -> 28 (-2; +2 new (hangsynth138, status150) -4 gone (hangsynth137, health180, push242, status149) = -2; scan snapshot 28, endprobe 28).
Depth≤2 nonzero total 7671026 -> 7615140 (-55886; gone nonzero -55886 (40288 (phase-hangsynth137) + 2597 (phase-health180) + 13001 (phase-status149)),
new nonzero +0 (phase-status150 zero, phase-hangsynth138 zero),
changed continuing +0,
gone zero -1 dir (phase-push242),
guard/ipa/muperfect delta 0,
net -55886).
Arithmetic: 7615140-7671026=-55886
Arithmetic: 1366762164-1366818050=-55886
Arithmetic: 1367084995-1367140881=-55886
Arithmetic: 28-30=-2
Arithmetic: 4-7=-3
Arithmetic: 24-23=1
Arithmetic: 7671026-55886=7615140
Arithmetic: -55886+0=-55886
Arithmetic: 40288+2597+13001=55886
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
DU nonzero total 1366818050 -> 1366762164 (-55886). All-phase du
total 1367140881 -> 1367084995 (-55886). Zero count 23 -> 24
(depth≤2; gone nonzero hangsynth137/health180/status149, gone zero push242, new zero hangsynth138/status150).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS187 audit PRESENT at probe and at endprobe, scratch ABSENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 08:07:14. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.852h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.920h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.221h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.469h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.157h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.827h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.323h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.127h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.127h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.126h) |
| tmp/phase-hangsynth138 | 0 | 0 | 0 | 2026-12-12T08:07:06+02:00 | 2026-12-12T08:07:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.002h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.126h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.408h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.120h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.121h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.120h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.327h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.773h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.671h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.072h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.072h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.071h) |
| tmp/phase-status150 | 0 | 0 | 0 | 2026-12-12T08:06:56+02:00 | 2026-12-12T08:06:56+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.005h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.071h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.284h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.671h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.771h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.081h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release162 tmp/phase-hangsynth137 tmp/phase-health181 tmp/phase-assets187 tmp/phase-devsess33 tmp/phase-push242 no dir at snapshot scan.
Endprobe churn: +0 28 -> 28 excl. own (listdir only, no new/gone); sibling snapshots probe vs endprobe NOT identical (devsess33 landed, status150 logs 0->1).
ASSETS187 sibling audit PRESENT at probe and at endprobe (24829 B, logs 9 -> 9, scratch ABSENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 1 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7615140 B; nonzero `du -sb` total
 1366762164 B (fd10 + drivers2 deep trees dominate; muperfect
 du 322831 below depth2 excluded from nonzero-depth2 total —
 incl. it all-phase du total 1367084995 B). Oldest dir is
 phase-drivers2 2026-12-11T19:05:26+02:00 (13.030h old);
 oldest depth≤2 newest
 (excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.408h old);
 drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
 (10.173h old); touch newest 2026-12-11T19:50:13+02:00 (12.284h old);
 every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:07:14+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE193/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:07:14+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE193 tokens
(untouched vs TMPIMAGE193); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.323 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.827 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.327 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:07:14+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.323h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.827h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.327h remaining). Live depth≤2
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
status150/release162/hangsynth137/health181/assets187/devsess33/push242/tmpimage194 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE193 hours 12.354/13.858/12.358 at its probe, TMPIMAGE192 hours 12.405/13.909/12.409, TMPIMAGE191 hours 12.441/13.945/12.445, TMPIMAGE190 hours 12.464/13.969/12.468, TMPIMAGE189 hours 12.499/14.003/12.502, TMPIMAGE188 hours 12.540/14.044/12.544, TMPIMAGE187 hours 12.565/14.069/12.569, TMPIMAGE186 hours 12.606/14.110/12.610, TMPIMAGE185 hours 12.631/14.135/12.635, TMPIMAGE184 hours 12.668/14.172/12.672, TMPIMAGE183 hours 12.696/14.200/12.700 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage194.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7615140,
NONZERO_TOTAL_BYTES_DU 1366762164, ALL_PHASE_DU_TOTAL 1367084995,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.323/13.827/12.327,
prior 12.354/13.858/12.358,
prior 12.405/13.909/12.409,
prior 12.441/13.945/12.445,
prior 12.464/13.969/12.468,
prior 12.499/14.003/12.502,
prior 12.540/14.044/12.544,
prior 12.565/14.069/12.569,
prior 12.606/14.110/12.610,
prior 12.631/14.135/12.635,
prior 12.668/14.172/12.672,
prior 12.696/14.200/12.700,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status150
tmp/phase-release162 tmp/phase-hangsynth137
tmp/phase-health181 tmp/phase-assets187
tmp/phase-devsess33 tmp/phase-push242
tmp/phase-tmpimage194
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-hangsynth138 tmp/phase-status150
tmp/phase-hangsynth137 tmp/phase-health180 tmp/phase-push242 tmp/phase-status149
tmp/stockxbl/xbl.elf,
delta arithmetic 7615140-7671026=-55886,
1366762164-1366818050=-55886, 1367084995-1367140881=-55886,
28-30=-2, 4-7=-3, 24-23=1,
7668420608, 7670980608, 7678676992, 7659601920, 7688757248, 7702106112, 7712190464, 7719309312, 7721402368, 7729848320, 7729963008, 7738093568, 7739711488, 7757783040, 7763193856,
55886, -2560000,
13.030, 12.408, 12.284, 10.173,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage194-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage194/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage194-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage194-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage194-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage194-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage194.py`,
`logs/phase-tmpimage194-*.log`.
