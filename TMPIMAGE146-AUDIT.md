# TMPIMAGE146 audit — `tmp/phase-*` census #146 (REPORT ONLY)

Lane TMPIMAGE146. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage146/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage146-*.log`.
Harness: `scripts/test-tmpimage146.py`.

Sources read: `TMPIMAGE145-AUDIT.md` (30 dirs excl. own, 7 nonzero
7659951 B depth≤2 / 1366806975 B du, 23 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 13.739h /
drivers2 15.243h / pack10 13.742h remaining then at
2026-12-12T06:42:18+02:00, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS143-AUDIT.md` sibling
snapshot-or-absent (ABSENT at probe and at endprobe this lane,
see below).
Primary evidence: `logs/phase-tmpimage146-census.log` (probe
2026-12-12T06:43:46+02:00, cutoff 2026-12-11T06:43:46+02:00;
end listdir re-check in same log 2026-12-12T06:43:47+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status120 audit ABSENT logs 1 scratch PRESENT;
release120 audit PRESENT 28310 logs 1 scratch PRESENT;
hangsynth110 audit ABSENT logs 1 scratch PRESENT;
shafix75 audit ABSENT logs 1 scratch PRESENT;
assets143 audit ABSENT logs 3 scratch PRESENT;
phoneready24 audit ABSENT logs 0 scratch PRESENT;
push210 audit PRESENT 4446 logs 3 scratch ABSENT;
push211 audit ABSENT logs 0 scratch ABSENT;
tmpimage146 audit ABSENT logs 1 scratch PRESENT;
PUSH_VARIANT_LIVE PUSH210;
ACTIVE_NAMES phase-assets143 phase-hangsynth110 phase-phoneready24 phase-release120 phase-shafix75 phase-status120 phase-tmpimage146.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
6 of 7 briefed excl. own (assets143 present 3136 B, hangsynth110 present 44738 B, phoneready24 present 0 B, release120 present 0 B, shafix75 present 0 B, status120 present 4031 B; push210 no dir at snapshot, push211 entirely ABSENT so live variant = push210).
Own `phase-tmpimage146` excluded from counts.
Churn TMPIMAGE145 probe (06:42:18) -> this probe scan (06:43:46):
`phase-assets143`, `phase-phoneready24`, `phase-release120`, `phase-shafix75`, `phase-status120` dirs new at census snapshot vs TMPIMAGE145 census;
`phase-assets142`, `phase-health146`, `phase-push210`, `phase-status119` gone vs TMPIMAGE145 census;
`phase-hangsynth110` still present, size 0 -> 44738 B;
guard trio + ipa + muperfect unchanged;
ASSETS143 audit ABSENT at probe and at endprobe (logs 3 at both, scratch PRESENT at both; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:43:46 -> 06:43:47: no dir new/gone (31 -> 31 excl. own, listdir only);
sibling snapshots unchanged at probe vs endprobe (census log SIBLING ENDPROBE lines).

Disk watch: census-live DF_FREE_LIVE 7961772032 at probe
(census log). TMPIMAGE145 probe token 7967043584, TMPIMAGE144 probe token 7968624640, TMPIMAGE143 probe token 7971840000, TMPIMAGE142 probe token 7979261952, TMPIMAGE141 probe token 7990595584, TMPIMAGE140 probe token 7992934400 carried here in arithmetic.
Arithmetic: 7961772032-7967043584=-5271552
Arithmetic: 7961772032-7968624640=-6852608
Arithmetic: 7961772032-7971840000=-10067968
Arithmetic: 7961772032-7979261952=-17489920
Arithmetic: 7961772032-7990595584=-28823552
Arithmetic: 7961772032-7992934400=-31162368
Live free vs TMPIMAGE145 probe by -5271552 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7961772032 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7667045
- NONZERO_TOTAL_BYTES_DU 1366814069
- ALL_PHASE_DU_TOTAL 1367136900
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7961772032

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-145 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage146` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status120/release120/hangsynth110/shafix75/assets143/phoneready24/push210-or-211 + own — push211 ABSENT, live variant push210 no dir; present as dir at snapshot: 6 of 7 excl. own);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-assets143/hangsynth110/phoneready24/release120/shafix75/status120 briefed ACTIVE and present; phase-push210 briefed ACTIVE-live-variant but no dir at snapshot; phase-push211 absent entirely).

## Delta vs TMPIMAGE145

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE145:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE145 census snapshot: `phase-assets142`, `phase-health146`, `phase-push210`, `phase-status119`.
New at census snapshot scan: `phase-assets143`, `phase-phoneready24`, `phase-release120`, `phase-shafix75`, `phase-status120`.
Phase dirs excl. own 30 -> 31 (+1; +5 new -4 gone = +1; scan snapshot, endprobe unchanged).
Depth≤2 nonzero total 7659951 -> 7667045 (+7094; gone nonzero +44811,
new nonzero +7167 (phase-assets143 3136 + phase-status120 4031, plus zero phoneready24/release120/shafix75),
hangsynth110 delta +44738 (0 -> 44738),
net +7094).
Arithmetic: 7667045-7659951=7094
Arithmetic: 1366814069-1366806975=7094
Arithmetic: 1367136900-1367129806=7094
Arithmetic: 31-30=1
Arithmetic: 7-7=0
Arithmetic: 24-23=1
Arithmetic: 20571+18976+5264=44811
Arithmetic: 3136+4031=7167
Arithmetic: 7659951-44811=7615140
Arithmetic: 7615140+7167=7622307
Arithmetic: 7622307+44738=7667045
Arithmetic: 3136+11997+1668659+44738+117808+5816676+4031=7667045
Arithmetic: 3136+430722241+929689528+44738+117808+6232587+4031=1366814069
Arithmetic: 1366814069+322831=1367136900
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 7497332+117808=7615140
Arithmetic: 7615140+44811=7659951
Arithmetic: 1366644356+117808=1366762164
DU nonzero total 1366806975 -> 1366814069 (+7094). All-phase du
total 1367129806 -> 1367136900 (+7094). Zero count 23 -> 24
(depth≤2; gone zero push210, gone nonzero assets142/health146/status119, new zero phoneready24/release120/shafix75, new nonzero assets143/status120, hangsynth110 zero -> nonzero).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS143 audit ABSENT at probe and endprobe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:43:46. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets143 | 3136 | 3136 | 1 | 2026-12-12T06:43:05+02:00 | 2026-12-12T06:43:05+02:00 | ACTIVE (briefed, 0.011h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.218h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.714h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth110 | 44738 | 44738 | 1 | 2026-12-12T06:42:26+02:00 | 2026-12-12T06:43:01+02:00 | ACTIVE (briefed, 0.013h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.017h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.718h remaining) |
| tmp/phase-phoneready24 | 0 | 0 | 0 | 2026-12-12T06:43:14+02:00 | 2026-12-12T06:43:14+02:00 | ACTIVE (briefed, 0.009h) ZERO depth≤2 |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-release120 | 0 | 0 | 0 | 2026-12-12T06:43:02+02:00 | 2026-12-12T06:43:02+02:00 | ACTIVE (briefed, 0.012h) ZERO depth≤2 |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-shafix75 | 0 | 0 | 0 | 2026-12-12T06:43:28+02:00 | 2026-12-12T06:43:28+02:00 | ACTIVE (briefed, 0.005h) ZERO depth≤2 |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status120 | 4031 | 4031 | 1 | 2026-12-12T06:43:26+02:00 | 2026-12-12T06:43:26+02:00 | ACTIVE (briefed, 0.006h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-push210 no dir at snapshot scan; tmp/phase-push211 ABSENT entirely (live variant PUSH210).
Endprobe churn: no dir new/gone 31 -> 31 excl. own (listdir only); sibling snapshots identical probe vs endprobe.
ASSETS143 sibling audit ABSENT at probe and at endprobe (logs 3 at both, scratch PRESENT at both); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
6 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7667045 B; nonzero `du -sb` total
1366814069 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367136900 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.639h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.017h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.782h old); touch newest 2026-12-11T19:50:13+02:00 (10.893h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:43:46+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE145/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T06:43:46+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE145 tokens
(untouched vs TMPIMAGE145); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.714 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.218 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.718 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:43:46+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.714h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 15.218h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.718h remaining). Live depth≤2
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
status120/release120/hangsynth110/shafix75/assets143/phoneready24/push210-or-211/tmpimage146 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE145 hours 13.739/15.243/13.742 at
its probe, TMPIMAGE144 hours 13.761/15.266/13.765, TMPIMAGE143 hours 13.784/15.289/13.788, TMPIMAGE142 hours 13.812/15.316/13.816 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage146.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7667045,
NONZERO_TOTAL_BYTES_DU 1366814069, ALL_PHASE_DU_TOTAL 1367136900,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.714/15.218/13.718,
prior 13.739/15.243/13.742,
prior 13.761/15.266/13.765,
prior 13.784/15.289/13.788,
prior 13.812/15.316/13.816,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status120
tmp/phase-release120 tmp/phase-hangsynth110
tmp/phase-shafix75 tmp/phase-assets143
tmp/phase-phoneready24 tmp/phase-push210
tmp/phase-push211 tmp/phase-tmpimage146
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets142 tmp/phase-health146
tmp/phase-status119,
tmp/stockxbl/xbl.elf,
delta arithmetic 7667045-7659951=7094,
1366814069-1366806975=7094, 1367136900-1367129806=7094,
31-30=1, 7-7=0, 24-23=1,
7961772032, 7967043584, 7968624640, 7971840000, 7979261952, 7990595584, 7992934400,
7167, 3136, 4031, 44811, 20571, 18976, 5264, 44738, 7094, -5271552, -6852608, -10067968, -17489920, -28823552, -31162368, 11.017, 10.893, 8.782, 11.639,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage146-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage146/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage146-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage146-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage146-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage146-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage146.py`,
`logs/phase-tmpimage146-*.log`.
