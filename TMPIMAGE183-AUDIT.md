# TMPIMAGE183 audit — `tmp/phase-*` census #183 (REPORT ONLY)

Lane TMPIMAGE183. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage183/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage183-*.log`.
Harness: `scripts/test-tmpimage183.py`.

Sources read: `TMPIMAGE182-AUDIT.md` (29 dirs excl. own, 6 nonzero
7621472 B depth≤2 / 1366768496 B du, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 12.730h /
drivers2 14.234h / pack10 12.734h remaining then at
2026-12-12T07:42:49+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS175-AUDIT.md` sibling
snapshot-or-absent (ABSENT at lane-start read attempt,
ABSENT at probe and at endprobe this lane, logs 3, scratch PRESENT;
see below).
Primary evidence: `logs/phase-tmpimage183-census.log` (probe
2026-12-12T07:44:52+02:00, cutoff 2026-12-11T07:44:52+02:00;
end listdir re-check in same log 2026-12-12T07:44:53+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status142 audit ABSENT logs 1 scratch PRESENT;
release152 audit PRESENT 30151 logs 1 scratch PRESENT;
hangsynth130 audit ABSENT logs 1 scratch PRESENT;
health170 audit PRESENT 20473 logs 18 scratch PRESENT;
assets175 audit ABSENT logs 3 scratch PRESENT;
stocksess31 audit PRESENT 15150 logs 5 scratch ABSENT;
push235 audit ABSENT logs 0 scratch ABSENT;
tmpimage183 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status142 phase-release152 phase-hangsynth130 phase-health170 phase-assets175 phase-stocksess31 phase-push235 phase-tmpimage183.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
5 of 7 briefed slots excl. own (assets175/hangsynth130/health170/release152/status142 present; push235/stocksess31 no dir at snapshot).
Own `phase-tmpimage183` excluded from counts.
Churn TMPIMAGE182 probe (07:42:49) -> this probe scan (07:44:52):
`phase-assets174`, `phase-health169`, `phase-release151` dirs gone vs TMPIMAGE182 census;
`phase-assets175`, `phase-hangsynth130`, `phase-health170`, `phase-release152`, `phase-status142` dirs new at census snapshot vs TMPIMAGE182 census;
guard trio + ipa + muperfect unchanged;
ASSETS175 audit ABSENT at lane-start read, at probe (logs 3, scratch PRESENT) and at endprobe (same; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:44:52 -> 07:44:53: dir list unchanged (31 -> 31 excl. own, listdir only, no new/gone);
sibling snapshots probe vs endprobe identical (SIBLING_IDENTICAL True).

Disk watch: census-live DF_FREE_LIVE 7738093568 at probe
(census log). TMPIMAGE182 probe token 7739711488, TMPIMAGE181 probe token 7757783040, TMPIMAGE180 probe token 7763193856, TMPIMAGE179 probe token 7766089728, TMPIMAGE178 probe token 7765405696, TMPIMAGE177 probe token 7772409856, TMPIMAGE176 probe token 7776866304, TMPIMAGE175 probe token 7779987456, TMPIMAGE174 probe token 7786213376, TMPIMAGE173 probe token 7791624192, TMPIMAGE172 probe token 7800160256, TMPIMAGE171 probe token 7805325312, TMPIMAGE170 probe token 7810498560, TMPIMAGE169 probe token 7817240576, TMPIMAGE168 probe token 7826722816, TMPIMAGE167 probe token 7827406848, TMPIMAGE166 probe token 7837749248, TMPIMAGE165 probe token 7844392960, TMPIMAGE164 probe token 7852814336, TMPIMAGE163 probe token 7866617856, TMPIMAGE162 probe token 7867883520 carried here in arithmetic.
Arithmetic: 7738093568-7739711488=-1617920
Arithmetic: 7738093568-7763193856=-25100288
Arithmetic: 7738093568-7766089728=-27996160
Live free vs TMPIMAGE182 probe by -1617920 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7738093568 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 9
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7696952
- NONZERO_TOTAL_BYTES_DU 1366843976
- ALL_PHASE_DU_TOTAL 1367166807
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7738093568

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-182 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage183` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status142/release152/hangsynth130/health170/assets175/stocksess31/push235 + own — assets175/hangsynth130/health170/release152/status142 present, push235/stocksess31 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa).

## Delta vs TMPIMAGE182

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE182:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE182 census scan: `phase-assets174`, `phase-health169`, `phase-release151`.
New at census snapshot scan: `phase-assets175`, `phase-hangsynth130`, `phase-health170`, `phase-release152`, `phase-status142`.
Changed continuing: none (guard/ipa/muperfect and all continuing zero dirs unchanged at depth≤2/du).
Phase dirs excl. own 29 -> 31 (+2; +5 new (assets175, hangsynth130, health170, release152, status142) -3 gone (assets174, health169, release151) = +2; scan snapshot 31, endprobe 31).
Depth≤2 nonzero total 7621472 -> 7696952 (+75480; gone nonzero -6332 (phase-assets174 3164, phase-health169 3168),
new nonzero +81812 (2656 (phase-assets175), 46852 (phase-hangsynth130), 20473 (phase-health170), 5766 (phase-release152), 6065 (phase-status142)),
changed continuing +0,
new zero +0 dirs,
gone zero -1 dir (phase-release151) counted in zero delta below,
guard/ipa/muperfect delta 0,
net +75480).
Arithmetic: 7696952-7621472=75480
Arithmetic: 1366843976-1366768496=75480
Arithmetic: 1367166807-1367091327=75480
Arithmetic: 31-29=2
Arithmetic: 9-6=3
Arithmetic: 22-23=-1
Arithmetic: 7696952-75480=7621472
Arithmetic: 1366843976-75480=1366768496
Arithmetic: 1367166807-75480=1367091327
Arithmetic: 3164+3168=6332
Arithmetic: 2656+46852+20473+5766+6065=81812
Arithmetic: -6332+81812=75480
Arithmetic: 1668659+11997+5816676+117808+2656+46852+20473+5766+6065=7696952
Arithmetic: 929689528+430722241+6232587+117808+2656+46852+20473+5766+6065=1366843976
Arithmetic: 1366843976+322831=1367166807
DU nonzero total 1366768496 -> 1366843976 (+75480). All-phase du
total 1367091327 -> 1367166807 (+75480). Zero count 23 -> 22
(depth≤2; gone zero release151, gone nonzero assets174/health169, new nonzero assets175/hangsynth130/health170/release152/status142, new zero none).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS175 audit ABSENT at lane-start read, at probe and at endprobe, scratch PRESENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:44:52. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.479h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.547h) |
| tmp/phase-assets175 | 2656 | 2656 | 1 | 2026-12-12T07:44:09+02:00 | 2026-12-12T07:44:09+02:00 | ACTIVE briefed (<24h, 0.012h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.848h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.096h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.785h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.200h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.696h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.754h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.754h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.753h) |
| tmp/phase-hangsynth130 | 46852 | 46852 | 2 | 2026-12-12T07:44:41+02:00 | 2026-12-12T07:44:48+02:00 | ACTIVE briefed (<24h, 0.001h) |
| tmp/phase-health170 | 20473 | 20473 | 1 | 2026-12-12T07:44:49+02:00 | 2026-12-12T07:44:49+02:00 | ACTIVE briefed (<24h, 0.001h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.753h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.035h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.747h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.748h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.747h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.700h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.400h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.298h) |
| tmp/phase-release152 | 5766 | 5766 | 2 | 2026-12-12T07:44:28+02:00 | 2026-12-12T07:44:28+02:00 | ACTIVE briefed (<24h, 0.006h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.699h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.699h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.698h) |
| tmp/phase-status142 | 6065 | 6065 | 1 | 2026-12-12T07:44:06+02:00 | 2026-12-12T07:44:06+02:00 | ACTIVE briefed (<24h, 0.013h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.698h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.911h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.298h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.398h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.708h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-push235 tmp/phase-stocksess31 no dir at snapshot scan.
Endprobe churn: +0 31 -> 31 excl. own (listdir only, no new/gone); sibling snapshots probe vs endprobe identical.
ASSETS175 sibling audit ABSENT at lane-start read, at probe and at endprobe (logs 3, scratch PRESENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 9,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
5 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7696952 B; nonzero `du -sb` total
1366843976 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367166807 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.657h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.035h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.800h old); touch newest 2026-12-11T19:50:13+02:00 (11.911h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:44:52+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE182/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:44:52+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE182 tokens
(untouched vs TMPIMAGE182); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.696 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.200 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.700 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:44:52+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.696h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.200h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.700h remaining). Live depth≤2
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
status142/release152/hangsynth130/health170/assets175/stocksess31/push235/tmpimage183 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
checkfix 20:39:06, winhostspec 21:20:57, drivers2 guard 21:56:52) —
re-census then. Prior TMPIMAGE182 hours 12.730/14.234/12.734 at its probe, TMPIMAGE181 hours 12.758/14.262/12.762, TMPIMAGE180 hours 12.791/14.295/12.795 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage183.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 9,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7696952,
NONZERO_TOTAL_BYTES_DU 1366843976, ALL_PHASE_DU_TOTAL 1367166807,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.696/14.200/12.700,
prior 12.730/14.234/12.734,
prior 12.758/14.262/12.762,
prior 12.791/14.295/12.795,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status142
tmp/phase-release152 tmp/phase-hangsynth130
tmp/phase-health170 tmp/phase-assets175
tmp/phase-stocksess31 tmp/phase-push235
tmp/phase-tmpimage183
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets174
tmp/phase-health169 tmp/phase-release151,
tmp/stockxbl/xbl.elf,
delta arithmetic 7696952-7621472=75480,
1366843976-1366768496=75480, 1367166807-1367091327=75480,
31-29=2, 9-6=3, 22-23=-1,
7738093568, 7739711488, 7757783040, 7763193856, 7766089728,
75480, -1617920,
12.657, 12.035, 11.911, 9.800,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage183-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage183/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage183-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage183-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage183-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage183-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage183.py`,
`logs/phase-tmpimage183-*.log`.
