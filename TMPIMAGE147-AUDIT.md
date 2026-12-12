# TMPIMAGE147 audit — `tmp/phase-*` census #147 (REPORT ONLY)

Lane TMPIMAGE147. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage147/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage147-*.log`.
Harness: `scripts/test-tmpimage147.py`.

Sources read: `TMPIMAGE146-AUDIT.md` (31 dirs excl. own, 7 nonzero
7667045 B depth≤2 / 1366814069 B du, 24 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 13.714h /
drivers2 15.218h / pack10 13.718h remaining then at
2026-12-12T06:43:46+02:00, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS143-AUDIT.md` sibling
snapshot-or-absent (PRESENT 35970 at probe and at endprobe this lane,
see below).
Primary evidence: `logs/phase-tmpimage147-census.log` (probe
2026-12-12T06:45:08+02:00, cutoff 2026-12-11T06:45:08+02:00;
end listdir re-check in same log 2026-12-12T06:45:09+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status120 audit PRESENT 48714 logs 2 scratch PRESENT;
release120 audit PRESENT 28540 logs 5 scratch ABSENT;
hangsynth110 audit ABSENT logs 2 scratch PRESENT;
shafix75 audit ABSENT logs 11 scratch PRESENT;
assets143 audit PRESENT 35970 logs 4 scratch PRESENT;
phoneready24 audit PRESENT 10027 logs 7 scratch ABSENT;
push211 audit ABSENT logs 0 scratch PRESENT;
push210 audit PRESENT 4446 logs 3 scratch ABSENT;
tmpimage147 audit ABSENT logs 1 scratch PRESENT;
PUSH_VARIANT_LIVE PUSH211;
ACTIVE_NAMES phase-assets143 phase-hangsynth110 phase-push211 phase-shafix75 phase-status120 phase-tmpimage147.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
5 of 7 briefed excl. own (assets143 present 26186 B, hangsynth110 present 44738 B, push211 present 0 B, shafix75 present 0 B, status120 present 20978 B; release120 no dir at snapshot, phoneready24 no dir at snapshot, push211 is live variant).
Own `phase-tmpimage147` excluded from counts.
Churn TMPIMAGE146 probe (06:43:46) -> this probe scan (06:45:08):
`phase-push211`, `phase-release121` dirs new at census snapshot vs TMPIMAGE146 census;
`phase-phoneready24`, `phase-release120` gone vs TMPIMAGE146 census;
`phase-assets143` 3136 -> 26186 B (+23050), `phase-status120` 4031 -> 20978 B (+16947), `phase-hangsynth110` unchanged 44738 B;
guard trio + ipa + muperfect unchanged;
ASSETS143 audit PRESENT 35970 at probe (logs 4) and at endprobe (logs 5, scratch PRESENT at both; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:45:08 -> 06:45:09: `phase-status120` gone (31 -> 30 excl. own, listdir only);
sibling snapshots unchanged at probe vs endprobe except assets143 logs 4 -> 5 (census log SIBLING ENDPROBE lines).

Disk watch: census-live DF_FREE_LIVE 7954300928 at probe
(census log). TMPIMAGE146 probe token 7961772032, TMPIMAGE145 probe token 7967043584, TMPIMAGE144 probe token 7968624640, TMPIMAGE143 probe token 7971840000, TMPIMAGE142 probe token 7979261952, TMPIMAGE141 probe token 7990595584, TMPIMAGE140 probe token 7992934400 carried here in arithmetic.
Arithmetic: 7954300928-7961772032=-7471104
Arithmetic: 7954300928-7967043584=-12742656
Arithmetic: 7954300928-7968624640=-14323712
Arithmetic: 7954300928-7971840000=-17539072
Arithmetic: 7954300928-7979261952=-24961024
Arithmetic: 7954300928-7990595584=-36294656
Arithmetic: 7954300928-7992934400=-38633472
Live free vs TMPIMAGE146 probe by -7471104 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7954300928 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 8
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7711954
- NONZERO_TOTAL_BYTES_DU 1366858978
- ALL_PHASE_DU_TOTAL 1367181809
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7954300928

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-146 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage147` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status120/release120/hangsynth110/shafix75/assets143/phoneready24/push211 + own — push211 present scratch, live variant push211 when push210 probed for comparison);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-assets143/hangsynth110/push211/shafix75/status120 briefed ACTIVE and present; phase-release120 briefed ACTIVE but no dir at snapshot; phase-phoneready24 briefed ACTIVE but no dir at snapshot; phase-release121 new <24h ACTIVE-UNKNOWN, not briefed).

## Delta vs TMPIMAGE146

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE146:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE146 census snapshot: `phase-phoneready24`, `phase-release120`.
New at census snapshot scan: `phase-push211`, `phase-release121`.
Phase dirs excl. own 31 -> 31 (+0; +2 new -2 gone = +0; scan snapshot, endprobe 30 after status120 cleaned).
Depth≤2 nonzero total 7667045 -> 7711954 (+44909; gone nonzero +0,
new nonzero +4912 (phase-release121 4912, plus zero push211),
assets143 delta +23050 (3136 -> 26186), status120 delta +16947 (4031 -> 20978),
net +44909).
Arithmetic: 7711954-7667045=44909
Arithmetic: 1366858978-1366814069=44909
Arithmetic: 1367181809-1367136900=44909
Arithmetic: 31-31=0
Arithmetic: 8-7=1
Arithmetic: 23-24=-1
Arithmetic: 26186-3136=23050
Arithmetic: 20978-4031=16947
Arithmetic: 23050+16947=39997
Arithmetic: 39997+4912=44909
Arithmetic: 7667045+39997=7707042
Arithmetic: 7707042+4912=7711954
Arithmetic: 26186+11997+1668659+44738+117808+5816676+4912+20978=7711954
Arithmetic: 26186+430722241+929689528+44738+117808+6232587+4912+20978=1366858978
Arithmetic: 1366858978+322831=1367181809
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 7497332+117808=7615140
Arithmetic: 7615140+0=7615140
Arithmetic: 1366644356+117808=1366762164
DU nonzero total 1366814069 -> 1366858978 (+44909). All-phase du
total 1367136900 -> 1367181809 (+44909). Zero count 24 -> 23
(depth≤2; gone zero phoneready24/release120, new zero push211, new nonzero release121, assets143/status120 nonzero -> nonzero larger).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS143 audit PRESENT 35970 at probe and endprobe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:45:08. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets143 | 26186 | 26186 | 2 | 2026-12-12T06:44:06+02:00 | 2026-12-12T06:44:58+02:00 | ACTIVE (briefed, 0.003h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.196h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.691h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth110 | 44738 | 44738 | 1 | 2026-12-12T06:42:26+02:00 | 2026-12-12T06:43:01+02:00 | ACTIVE (briefed, 0.035h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.039h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.695h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-push211 | 0 | 0 | 0 | 2026-12-12T06:44:16+02:00 | 2026-12-12T06:44:16+02:00 | ACTIVE (briefed, 0.014h) ZERO depth≤2 |
| tmp/phase-release121 | 4912 | 4912 | 1 | 2026-12-12T06:45:07+02:00 | 2026-12-12T06:45:07+02:00 | ACTIVE-UNKNOWN (<24h, 0.000h; new, not briefed) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-shafix75 | 0 | 0 | 0 | 2026-12-12T06:43:28+02:00 | 2026-12-12T06:43:28+02:00 | ACTIVE (briefed, 0.028h) ZERO depth≤2 |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status120 | 20978 | 20978 | 2 | 2026-12-12T06:44:37+02:00 | 2026-12-12T06:44:37+02:00 | ACTIVE (briefed, 0.008h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release120 no dir at snapshot scan; tmp/phase-phoneready24 no dir at snapshot scan (live variant PUSH211, push210 probed scratch ABSENT).
Endprobe churn: phase-status120 gone 31 -> 30 excl. own (listdir only); sibling snapshots identical probe vs endprobe except assets143 logs 4 -> 5.
ASSETS143 sibling audit PRESENT 35970 at probe and at endprobe (logs 4 -> 5, scratch PRESENT at both); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
5 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7711954 B; nonzero `du -sb` total
1366858978 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367181809 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.661h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.039h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.804h old); touch newest 2026-12-11T19:50:13+02:00 (10.915h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:45:08+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE146/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T06:45:08+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE146 tokens
(untouched vs TMPIMAGE146); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.691 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.196 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.695 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:45:08+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.691h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 15.196h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.695h remaining). Live depth≤2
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
status120/release120/hangsynth110/shafix75/assets143/phoneready24/push211/tmpimage147 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE146 hours 13.714/15.218/13.718 at
its probe, TMPIMAGE145 hours 13.739/15.243/13.742, TMPIMAGE144 hours 13.761/15.266/13.765, TMPIMAGE143 hours 13.784/15.289/13.788, TMPIMAGE142 hours 13.812/15.316/13.816 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage147.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7711954,
NONZERO_TOTAL_BYTES_DU 1366858978, ALL_PHASE_DU_TOTAL 1367181809,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.691/15.196/13.695,
prior 13.714/15.218/13.718,
prior 13.739/15.243/13.742,
prior 13.761/15.266/13.765,
prior 13.784/15.289/13.788,
prior 13.812/15.316/13.816,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status120
tmp/phase-release120 tmp/phase-hangsynth110
tmp/phase-shafix75 tmp/phase-assets143
tmp/phase-phoneready24 tmp/phase-push211
tmp/phase-tmpimage147
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-release121 tmp/phase-push210,
tmp/stockxbl/xbl.elf,
delta arithmetic 7711954-7667045=44909,
1366858978-1366814069=44909, 1367181809-1367136900=44909,
31-31=0, 8-7=1, 23-24=-1,
7954300928, 7961772032, 7967043584, 7968624640, 7971840000, 7979261952, 7990595584, 7992934400,
44909, 39997, 23050, 16947, 4912, 26186, 20978, 7707042, -7471104, -12742656, -14323712, -17539072, -24961024, -36294656, -38633472, 11.039, 10.915, 8.804, 11.661,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage147-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage147/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage147-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage147-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage147-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage147-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage147.py`,
`logs/phase-tmpimage147-*.log`.
