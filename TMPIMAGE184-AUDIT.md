# TMPIMAGE184 audit — `tmp/phase-*` census #184 (REPORT ONLY)

Lane TMPIMAGE184. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage184/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage184-*.log`.
Harness: `scripts/test-tmpimage184.py`.

Sources read: `TMPIMAGE183-AUDIT.md` (31 dirs excl. own, 9 nonzero
7696952 B depth≤2 / 1366843976 B du, 22 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 12.696h /
drivers2 14.200h / pack10 12.700h remaining then at
2026-12-12T07:44:52+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS176-AUDIT.md` sibling
snapshot-or-absent (ABSENT at lane-start read attempt,
ABSENT at probe and at endprobe this lane, logs 3, scratch PRESENT;
see below).
Primary evidence: `logs/phase-tmpimage184-census.log` (probe
2026-12-12T07:46:32+02:00, cutoff 2026-12-11T07:46:32+02:00;
end listdir re-check in same log 2026-12-12T07:46:33+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status143 audit ABSENT logs 0 scratch PRESENT;
release153 audit PRESENT 29620 logs 1 scratch PRESENT;
hangsynth130 audit ABSENT logs 3 scratch PRESENT;
health171 audit PRESENT 18982 logs 17 scratch PRESENT;
assets176 audit ABSENT logs 3 scratch PRESENT;
pitgate28 audit PRESENT 8743 logs 6 scratch ABSENT;
push235 audit ABSENT logs 0 scratch ABSENT;
tmpimage184 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status143 phase-release153 phase-hangsynth130 phase-health171 phase-assets176 phase-pitgate28 phase-push235 phase-tmpimage184.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
5 of 7 briefed slots excl. own (assets176/hangsynth130/health171/release153/status143 present; pitgate28/push235 no dir at snapshot).
Own `phase-tmpimage184` excluded from counts.
Churn TMPIMAGE183 probe (07:44:52) -> this probe scan (07:46:32):
`phase-assets175`, `phase-health170`, `phase-release152`, `phase-status142` dirs gone vs TMPIMAGE183 census;
`phase-assets176`, `phase-health171`, `phase-release153`, `phase-status143` dirs new at census snapshot vs TMPIMAGE183 census;
guard trio + ipa + muperfect unchanged;
ASSETS176 audit ABSENT at lane-start read, at probe (logs 3, scratch PRESENT) and at endprobe (same; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:46:32 -> 07:46:33: dir list unchanged (31 -> 31 excl. own, listdir only, no new/gone);
sibling snapshots probe vs endprobe identical (SIBLING_IDENTICAL True).

Disk watch: census-live DF_FREE_LIVE 7729963008 at probe
(census log). TMPIMAGE183 probe token 7738093568, TMPIMAGE182 probe token 7739711488, TMPIMAGE181 probe token 7757783040, TMPIMAGE180 probe token 7763193856, TMPIMAGE179 probe token 7766089728, TMPIMAGE178 probe token 7765405696 carried here in arithmetic.
Arithmetic: 7729963008-7738093568=-8130560
Arithmetic: 7729963008-7739711488=-9748480
Arithmetic: 7729963008-7763193856=-33230848
Arithmetic: 7729963008-7757783040=-27820032
Live free vs TMPIMAGE183 probe by -8130560 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7729963008 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7679611
- NONZERO_TOTAL_BYTES_DU 1366826635
- ALL_PHASE_DU_TOTAL 1367149466
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7729963008

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-183 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2, and briefed-ACTIVE zero dirs release153/status143).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage184` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status143/release153/hangsynth130/health171/assets176/pitgate28/push235 + own — assets176/hangsynth130/health171/release153/status143 present, pitgate28/push235 no dir at snapshot);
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

## Delta vs TMPIMAGE183

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE183:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE183 census scan: `phase-assets175`, `phase-health170`, `phase-release152`, `phase-status142`.
New at census snapshot scan: `phase-assets176`, `phase-health171`, `phase-release153`, `phase-status143`.
Changed continuing: `phase-hangsynth130` 46852 -> 57890 (+11038).
Phase dirs excl. own 31 -> 31 (+0; +4 new (assets176, health171, release153, status143) -4 gone (assets175, health170, release152, status142) = +0; scan snapshot 31, endprobe 31).
Depth≤2 nonzero total 7696952 -> 7679611 (-17341; gone nonzero -34960 (phase-assets175 2656, phase-health170 20473, phase-release152 5766, phase-status142 6065),
new nonzero +6581 (3233 (phase-assets176), 3348 (phase-health171)),
new zero +2 dirs (phase-release153, phase-status143),
changed continuing +11038 (phase-hangsynth130 46852 -> 57890),
gone zero +0 dirs,
guard/ipa/muperfect delta 0,
net -17341).
Arithmetic: 7679611-7696952=-17341
Arithmetic: 1366826635-1366843976=-17341
Arithmetic: 1367149466-1367166807=-17341
Arithmetic: 31-31=0
Arithmetic: 7-9=-2
Arithmetic: 24-22=2
Arithmetic: 7679611+17341=7696952
Arithmetic: 2656+20473+5766+6065=34960
Arithmetic: 3233+3348=6581
Arithmetic: 57890-46852=11038
Arithmetic: -34960+6581+11038=-17341
Arithmetic: 1668659+11997+5816676+117808+3233+57890+3348=7679611
Arithmetic: 929689528+430722241+6232587+117808+3233+57890+3348=1366826635
Arithmetic: 1366826635+322831=1367149466
DU nonzero total 1366843976 -> 1366826635 (-17341). All-phase du
total 1367166807 -> 1367149466 (-17341). Zero count 22 -> 24
(depth≤2; gone zero none, gone nonzero assets175/health170/release152/status142, new nonzero assets176/health171, new zero release153/status143).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS176 audit ABSENT at lane-start read, at probe and at endprobe, scratch PRESENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:46:32. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.507h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.575h) |
| tmp/phase-assets176 | 3233 | 3233 | 1 | 2026-12-12T07:46:03+02:00 | 2026-12-12T07:46:03+02:00 | ACTIVE briefed (<24h, 0.008h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.876h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.124h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.812h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.172h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.668h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.782h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.782h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.781h) |
| tmp/phase-hangsynth130 | 57890 | 57890 | 3 | 2026-12-12T07:46:12+02:00 | 2026-12-12T07:46:12+02:00 | ACTIVE briefed (<24h, 0.005h) |
| tmp/phase-health171 | 3348 | 3348 | 2 | 2026-12-12T07:45:51+02:00 | 2026-12-12T07:45:51+02:00 | ACTIVE briefed (<24h, 0.011h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.781h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.063h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.775h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.776h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.775h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.672h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.428h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.326h) |
| tmp/phase-release153 | 0 | 0 | 0 | 2026-12-12T07:46:02+02:00 | 2026-12-12T07:46:02+02:00 | ACTIVE briefed zero depth≤2 (<24h, 0.008h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.727h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.727h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.726h) |
| tmp/phase-status143 | 0 | 0 | 0 | 2026-12-12T07:45:57+02:00 | 2026-12-12T07:45:57+02:00 | ACTIVE briefed zero depth≤2 (<24h, 0.009h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.726h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.939h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.326h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.426h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.736h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-pitgate28 tmp/phase-push235 no dir at snapshot scan.
Endprobe churn: +0 31 -> 31 excl. own (listdir only, no new/gone); sibling snapshots probe vs endprobe identical.
ASSETS176 sibling audit ABSENT at lane-start read, at probe and at endprobe (logs 3, scratch PRESENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
5 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7679611 B; nonzero `du -sb` total
1366826635 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367149466 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.685h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.063h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.828h old); touch newest 2026-12-11T19:50:13+02:00 (11.939h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:46:32+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE183/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:46:32+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE183 tokens
(untouched vs TMPIMAGE183); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.668 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.172 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.672 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:46:32+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.668h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.172h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.672h remaining). Live depth≤2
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
status143/release153/hangsynth130/health171/assets176/pitgate28/push235/tmpimage184 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE183 hours 12.696/14.200/12.700 at its probe, TMPIMAGE182 hours 12.730/14.234/12.734, TMPIMAGE181 hours 12.758/14.262/12.762 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage184.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7679611,
NONZERO_TOTAL_BYTES_DU 1366826635, ALL_PHASE_DU_TOTAL 1367149466,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.668/14.172/12.672,
prior 12.696/14.200/12.700,
prior 12.730/14.234/12.734,
prior 12.758/14.262/12.762,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status143
tmp/phase-release153 tmp/phase-hangsynth130
tmp/phase-health171 tmp/phase-assets176
tmp/phase-pitgate28 tmp/phase-push235
tmp/phase-tmpimage184
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets175
tmp/phase-health170 tmp/phase-release152
tmp/phase-status142 tmp/phase-assets176
tmp/phase-health171 tmp/phase-release153
tmp/phase-status143,
tmp/stockxbl/xbl.elf,
delta arithmetic 7679611-7696952=-17341,
1366826635-1366843976=-17341, 1367149466-1367166807=-17341,
31-31=0, 7-9=-2, 24-22=2,
7729963008, 7738093568, 7739711488, 7757783040, 7763193856,
-17341, -8130560,
12.685, 12.063, 11.939, 9.828,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage184-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage184/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage184-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage184-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage184-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage184-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage184.py`,
`logs/phase-tmpimage184-*.log`.
