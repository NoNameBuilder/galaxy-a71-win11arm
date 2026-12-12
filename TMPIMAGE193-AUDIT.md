# TMPIMAGE193 audit — `tmp/phase-*` census #193 (REPORT ONLY)

Lane TMPIMAGE193. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage193/` (census script, removed
at end, verified absent; project scratch ABSENT at probe and
endprobe snapshots below — own scratch is this census dir itself).
Logs: `logs/phase-tmpimage193-*.log`.
Harness: `scripts/test-tmpimage193.py`.

Sources read: `TMPIMAGE192-AUDIT.md` (29 dirs excl. own, 7 nonzero
7634313 B depth≤2 / 1366781337 B du, 22 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 12.405h /
drivers2 13.909h / pack10 12.409h remaining then at
2026-12-12T08:02:17+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS186-AUDIT.md` sibling
snapshot-or-absent (PRESENT at probe 24125 B, logs 9, scratch ABSENT, PRESENT at endprobe 24125 B, logs 9; see below).
Primary evidence: `logs/phase-tmpimage193-census.log` (probe
 2026-12-12T08:05:20+02:00, cutoff 2026-12-11T08:05:20+02:00;
end listdir re-check in same log 2026-12-12T08:05:21+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status149 audit PRESENT 53971 logs 1 scratch PRESENT;
release161 audit PRESENT 30462 logs 5 scratch ABSENT;
hangsynth137 audit ABSENT logs 2 scratch PRESENT;
health180 audit PRESENT 20388 logs 16 scratch PRESENT;
assets186 audit PRESENT 24125 logs 9 scratch ABSENT;
stocksess33 audit PRESENT 14610 logs 6 scratch ABSENT;
push241 audit PRESENT 4493 logs 4 scratch ABSENT;
tmpimage193 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status149 phase-release161 phase-hangsynth137 phase-health180 phase-assets186 phase-stocksess33 phase-push241 phase-tmpimage193.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 3 of 7 briefed slots excl. own (status149/hangsynth137/health180 present; release161/assets186/stocksess33/push241 no dir at snapshot).
Own `phase-tmpimage193` excluded from counts.
Churn TMPIMAGE192 probe (08:02:17) -> this probe scan (08:05:20):
`phase-assets185`, `phase-push241`, `phase-status148` dirs gone vs TMPIMAGE192 census;
`phase-hangsynth137`, `phase-health180`, `phase-push242`, `phase-status149` dirs new at census snapshot vs TMPIMAGE192 census;
guard trio + ipa + muperfect unchanged;
ASSETS186 audit PRESENT at probe (24125 B, logs 9, scratch ABSENT) and at endprobe (24125 B, logs 9, scratch ABSENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 08:05:20 -> 08:05:21: dir list unchanged (30 -> 30 excl. own, listdir only, no new/gone);
sibling snapshots probe vs endprobe identical (SIBLING_IDENTICAL True in census log logic: audits/logs/scratch all same).

Disk watch: census-live DF_FREE_LIVE 7670980608 at probe
(census log). TMPIMAGE192 probe token 7678676992, TMPIMAGE191 probe token 7659601920, TMPIMAGE190 probe token 7688757248, TMPIMAGE189 probe token 7702106112, TMPIMAGE188 probe token 7712190464, TMPIMAGE187 probe token 7719309312, TMPIMAGE186 probe token 7721402368, TMPIMAGE185 probe token 7729848320, TMPIMAGE184 probe token 7729963008, TMPIMAGE183 probe token 7738093568, TMPIMAGE182 probe token 7739711488, TMPIMAGE181 probe token 7757783040, TMPIMAGE180 probe token 7763193856 carried here in arithmetic.
Arithmetic: 7670980608-7678676992=-7696384
Arithmetic: 7670980608-7659601920=11378688
Arithmetic: 7670980608-7688757248=-17776640
Arithmetic: 7670980608-7702106112=-31125504
Arithmetic: 7670980608-7712190464=-41209856
Arithmetic: 7670980608-7719309312=-48328704
Arithmetic: 7670980608-7721402368=-50421760
Arithmetic: 7670980608-7729848320=-58867712
Arithmetic: 7670980608-7729963008=-58982400
Arithmetic: 7670980608-7738093568=-67112960
Arithmetic: 7670980608-7739711488=-68730880
Arithmetic: 7670980608-7757783040=-86802432
Arithmetic: 7670980608-7763193856=-92213248
Live free vs TMPIMAGE192 probe by -7696384 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7670980608 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7671026
- NONZERO_TOTAL_BYTES_DU 1366818050
- ALL_PHASE_DU_TOTAL 1367140881
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7670980608

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-192 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2, and briefed present all nonzero — status149/hangsynth137/health180 nonzero briefed present).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage193` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status149/release161/hangsynth137/health180/assets186/stocksess33/push241 + own — status149/hangsynth137/health180 present, release161/assets186/stocksess33/push241 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-push242).

## Delta vs TMPIMAGE192

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE192:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE192 census scan: `phase-assets185`, `phase-push241`, `phase-status148`.
New at census snapshot scan: `phase-hangsynth137`, `phase-health180`, `phase-push242`, `phase-status149`.
Changed continuing: guard/ipa/muperfect delta 0; no continuing nonzero dir size changed.
Phase dirs excl. own 29 -> 30 (+1; +4 new (hangsynth137, health180, push242, status149) -3 gone (assets185, push241, status148) = +1; scan snapshot 30, endprobe 30).
Depth≤2 nonzero total 7634313 -> 7671026 (+36713; gone nonzero -19173 (3096 (phase-assets185) + 2169 (phase-push241) + 13908 (phase-status148)),
new nonzero +55886 (40288 (phase-hangsynth137) + 2597 (phase-health180) + 13001 (phase-status149)),
new zero +0B dirs (phase-push242),
changed continuing +0,
gone zero -0 dir,
guard/ipa/muperfect delta 0,
net +36713).
Arithmetic: 7671026-7634313=36713
Arithmetic: 1366818050-1366781337=36713
Arithmetic: 1367140881-1367104168=36713
Arithmetic: 30-29=1
Arithmetic: 7-7=0
Arithmetic: 23-22=1
Arithmetic: 7634313+36713=7671026
Arithmetic: -19173+55886=36713
Arithmetic: 55886-19173=36713
Arithmetic: 40288+2597+13001=55886
Arithmetic: 3096+2169+13908=19173
Arithmetic: 40288+2597+11997+1668659+117808+5816676+13001=7671026
Arithmetic: 40288+2597+430722241+929689528+117808+6232587+13001=1366818050
Arithmetic: 1366818050+322831=1367140881
DU nonzero total 1366781337 -> 1366818050 (+36713). All-phase du
total 1367104168 -> 1367140881 (+36713). Zero count 22 -> 23
(depth≤2; gone nonzero assets185/push241/status148, new nonzero hangsynth137/health180/status149, new zero push242).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS186 audit PRESENT at probe and at endprobe, scratch ABSENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 08:05:20. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.820h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.888h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.189h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.437h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.125h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.858h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.354h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.095h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.095h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.094h) |
| tmp/phase-hangsynth137 | 40288 | 40288 | 1 | 2026-12-12T08:04:45+02:00 | 2026-12-12T08:04:45+02:00 | ACTIVE briefed (<24h, 0.009h) |
| tmp/phase-health180 | 2597 | 2597 | 1 | 2026-12-12T08:04:06+02:00 | 2026-12-12T08:04:06+02:00 | ACTIVE briefed (<24h, 0.020h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.094h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.376h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.088h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.089h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.088h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.358h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.741h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.639h) |
| tmp/phase-push242 | 0 | 0 | 0 | 2026-12-12T08:05:12+02:00 | 2026-12-12T08:05:12+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.002h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.040h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.040h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.039h) |
| tmp/phase-status149 | 13001 | 13001 | 1 | 2026-12-12T08:03:23+02:00 | 2026-12-12T08:03:23+02:00 | ACTIVE briefed (<24h, 0.032h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.039h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.252h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.639h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.739h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.049h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release161 tmp/phase-assets186 tmp/phase-stocksess33 tmp/phase-push241 no dir at snapshot scan.
Endprobe churn: +0 30 -> 30 excl. own (listdir only, no new/gone); sibling snapshots probe vs endprobe identical.
ASSETS186 sibling audit PRESENT at probe and at endprobe (24125 B, logs 9 -> 9, scratch ABSENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
 3 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7671026 B; nonzero `du -sb` total
 1366818050 B (fd10 + drivers2 deep trees dominate; muperfect
 du 322831 below depth2 excluded from nonzero-depth2 total —
 incl. it all-phase du total 1367140881 B). Oldest dir is
 phase-drivers2 2026-12-11T19:05:26+02:00 (12.998h old);
oldest depth≤2 newest
 (excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.376h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
 (10.141h old); touch newest 2026-12-11T19:50:13+02:00 (12.252h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:05:20+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE192/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:05:20+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE192 tokens
(untouched vs TMPIMAGE192); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.354 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.858 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.358 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:05:20+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.354h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.858h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.358h remaining). Live depth≤2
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
status149/release161/hangsynth137/health180/assets186/stocksess33/push241/tmpimage193 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE192 hours 12.405/13.909/12.409 at its probe, TMPIMAGE191 hours 12.441/13.945/12.445, TMPIMAGE190 hours 12.464/13.969/12.468, TMPIMAGE189 hours 12.499/14.003/12.502, TMPIMAGE188 hours 12.540/14.044/12.544, TMPIMAGE187 hours 12.565/14.069/12.569, TMPIMAGE186 hours 12.606/14.110/12.610, TMPIMAGE185 hours 12.631/14.135/12.635, TMPIMAGE184 hours 12.668/14.172/12.672, TMPIMAGE183 hours 12.696/14.200/12.700 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage193.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7671026,
NONZERO_TOTAL_BYTES_DU 1366818050, ALL_PHASE_DU_TOTAL 1367140881,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.354/13.858/12.358,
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
ACTIVE dirname tokens tmp/phase-status149
tmp/phase-release161 tmp/phase-hangsynth137
tmp/phase-health180 tmp/phase-assets186
tmp/phase-stocksess33 tmp/phase-push241
tmp/phase-tmpimage193
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-push242 tmp/phase-health180 tmp/phase-status149 tmp/phase-hangsynth137
tmp/phase-assets185 tmp/phase-push241 tmp/phase-status148
tmp/stockxbl/xbl.elf,
delta arithmetic 7671026-7634313=36713,
1366818050-1366781337=36713, 1367140881-1367104168=36713,
30-29=1, 7-7=0, 23-22=1,
7670980608, 7678676992, 7659601920, 7688757248, 7702106112, 7712190464, 7719309312, 7721402368, 7729848320, 7729963008, 7738093568, 7739711488, 7757783040, 7763193856,
36713, -7696384,
12.998, 12.376, 12.252, 10.141,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage193-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage193/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage193-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage193-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage193-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage193-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage193.py`,
`logs/phase-tmpimage193-*.log`.
