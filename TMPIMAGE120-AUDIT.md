# TMPIMAGE120 audit — `tmp/phase-*` census #120 (REPORT ONLY)

Lane TMPIMAGE120. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage120/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage120-*.log`.
Harness: `scripts/test-tmpimage120.py`.

Sources read: `TMPIMAGE119-AUDIT.md` (26 dirs excl. own, 4 nonzero
7615140 B depth≤2 / 1366762164 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.507h /
drivers2 16.011h / pack10 14.511h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS117-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe this lane,
29795 B, logs 8, scratch ABSENT at probe scan; see below).
Primary evidence: `logs/phase-tmpimage120-census.log` (probe
2026-12-12T05:58:08+02:00, cutoff 2026-12-11T05:58:08+02:00;
end listdir re-check in same log 2026-12-12T05:58:09+02:00,
names/mtimes only, no sizes).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status102 audit ABSENT logs 1 scratch PRESENT;
release100 audit ABSENT logs 0 scratch ABSENT;
hangsynth93 audit ABSENT logs 1 scratch PRESENT;
health129 audit PRESENT 21714 logs 18 scratch ABSENT;
assets117 audit PRESENT 29795 logs 8 scratch ABSENT;
pitgate18 audit ABSENT logs 1 scratch PRESENT;
push193 audit ABSENT logs 0 scratch PRESENT;
tmpimage120 audit ABSENT logs 1 scratch PRESENT (own).
ACTIVE_NAMES phase-status102 phase-release100 phase-hangsynth93 phase-health129 phase-assets117 phase-pitgate18 phase-push193 phase-tmpimage120.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed excl. own (status102 present 0 B;
release100 no dir at snapshot;
hangsynth93 present 48052 B;
health129 no dir at snapshot;
assets117 no dir at snapshot scan — `phase-assets117` present
in pre-census `ls` ~2026-12-12T05:57:56+02:00, gone by scan;
pitgate18 present 0 B;
push193 present 0 B).
Own `phase-tmpimage120` excluded from counts.
Churn TMPIMAGE119 probe (05:56:11) -> this probe scan (05:58:08):
`phase-status102` 0 B, `phase-hangsynth93` 48052 B,
`phase-pitgate18` 0 B, `phase-push193` 0 B dirs new vs TMPIMAGE119 census;
`phase-push192` 0 B gone vs TMPIMAGE119 census;
guard trio + ipa + muperfect unchanged;
ASSETS117 audit PRESENT at probe (29795 B, logs 8, scratch ABSENT at scan; sibling snapshot-or-absent, dir seen pre-census then gone).
Churn volatile during census minutes — snapshot only.
Endprobe churn 05:58:08 -> 05:58:09: no dir new/gone (29 -> 29 excl. own, listdir only);
sibling snapshots unchanged at endprobe except health129 audit size 21714 -> 21772 (census log ENDSIBLING lines).

Disk watch: census-live DF_FREE_LIVE 8110161920 at probe
(census log). TMPIMAGE119 probe token 8118411264, ASSETS117 start token 8114003968, ASSETS117 end token 8113778688, ASSETS116 start token 8120250368 carried here in arithmetic.
Arithmetic: 8110161920-8118411264=-8249344
Arithmetic: 8110161920-8114003968=-3842048
Arithmetic: 8110161920-8113778688=-3616768
Arithmetic: 8110161920-8120250368=-10088448
Arithmetic: 8110161920-8120197120=-10035200
Arithmetic: 8110161920-8135680000=-25518080
Live free below TMPIMAGE119 probe by 8249344 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8110161920 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7663192
- NONZERO_TOTAL_BYTES_DU 1366810216
- ALL_PHASE_DU_TOTAL 1367133047
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8110161920

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-119 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage120` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status102/release100/hangsynth93/health129/assets117/pitgate18/push193 + own — present as dir at snapshot: 4 of 7);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-status102/hangsynth93/pitgate18/push193 briefed ACTIVE and present; phase-assets117 briefed ACTIVE, dir gone at scan; phase-release100/health129 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE119

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE119:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE119 census snapshot: `phase-push192` 0.
New at census snapshot scan: `phase-status102` 0, `phase-hangsynth93` 48052, `phase-pitgate18` 0, `phase-push193` 0.
Changed: none among guard trio + ipa + muperfect (exact unchanged above).
Phase dirs excl. own 26 -> 29 (+3; +4 new -1 gone = +3; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7615140 -> 7663192 (+48052; gone nonzero -0,
new nonzero +48052,
net +48052).
Arithmetic: 7663192-7615140=48052
Arithmetic: 1366810216-1366762164=48052
Arithmetic: 1367133047-1367084995=48052
Arithmetic: 29-26=3
Arithmetic: 5-4=1
Arithmetic: 24-22=2
Arithmetic: 11997+1668659+117808+5816676+48052=7663192
Arithmetic: 430722241+929689528+117808+6232587+48052=1366810216
Arithmetic: 1366810216+322831=1367133047
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
DU nonzero total 1366762164 -> 1366810216 (+48052). All-phase du
total 1367084995 -> 1367133047 (+48052). Zero count 22 -> 24
(depth≤2; new zero status102/pitgate18/push193, gone zero push192; new nonzero hangsynth93).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:58:08. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.979h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.475h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth93 | 48052 | 48052 | 2 | 2026-12-12T05:58:02+02:00 | 2026-12-12T05:58:02+02:00 | ACTIVE (briefed) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 10.256h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.479h remaining) |
| tmp/phase-pitgate18 | 0 | 0 | 0 | 2026-12-12T05:58:04+02:00 | 2026-12-12T05:58:04+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push193 | 0 | 0 | 0 | 2026-12-12T05:58:00+02:00 | 2026-12-12T05:58:00+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status102 | 0 | 0 | 0 | 2026-12-12T05:57:10+02:00 | 2026-12-12T05:57:10+02:00 | ACTIVE (briefed; ZERO depth≤2) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release100, tmp/phase-health129, tmp/phase-assets117 no dir at snapshot scan.
Endprobe churn: no dir change 29 -> 29 excl. own (listdir only); sibling snapshots unchanged except health129 audit size.
ASSETS117 sibling audit PRESENT at probe (29795 B, logs 8, scratch ABSENT at scan); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
4 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7663192 B; nonzero `du -sb` total
1366810216 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367133047 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (10.878h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (10.256h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.021h old); touch newest 2026-12-11T19:50:13+02:00 (10.132h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:58:08+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE119/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:58:08 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE119 tokens
(untouched vs TMPIMAGE119); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.475 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.979 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.479 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:58:08+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.475h), before
2026-12-12T21:56:52+02:00 (drivers2, 15.979h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.479h). Live depth≤2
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
status102/release100/hangsynth93/health129/assets117/pitgate18/push193/tmpimage120 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE119 hours 14.507/16.011/14.511 at
its probe, TMPIMAGE118 hours 14.543/16.048/14.547 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage120.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7663192,
NONZERO_TOTAL_BYTES_DU 1366810216, ALL_PHASE_DU_TOTAL 1367133047,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.475/15.979/14.479,
prior 14.507/16.011/14.511,
prior 14.543/16.048/14.547,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status102
tmp/phase-release100 tmp/phase-hangsynth93
tmp/phase-health129 tmp/phase-assets117
tmp/phase-pitgate18 tmp/phase-push193
tmp/phase-tmpimage120 tmp/phase-fd10
tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/stockxbl/xbl.elf,
delta arithmetic 7663192-7615140=48052,
1366810216-1366762164=48052, 1367133047-1367084995=48052,
29-26=3, 5-4=1, 24-22=2,
8110161920, 8118411264, 8114003968, 8113778688, 8120250368, 8120197120, 8135680000,
21714, 21772, 29795, 48052, -8249344, -3842048, -3616768, -10088448, -10035200, -25518080, 10.256, 10.132, 8.021, 10.878,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage120-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage120/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage120-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage120-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage120-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage120-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage120.py`,
`logs/phase-tmpimage120-*.log`.
