# TMPIMAGE148 audit — `tmp/phase-*` census #148 (REPORT ONLY)

Lane TMPIMAGE148. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage148/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage148-*.log`.
Harness: `scripts/test-tmpimage148.py`.

Sources read: `TMPIMAGE147-AUDIT.md` (31 dirs excl. own, 8 nonzero
7711954 B depth≤2 / 1366858978 B du, 23 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 13.691h /
drivers2 15.196h / pack10 13.695h remaining then at
2026-12-12T06:45:08+02:00, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS144-AUDIT.md` sibling
snapshot-or-absent (ABSENT at probe and at endprobe this lane,
see below).
Primary evidence: `logs/phase-tmpimage148-census.log` (probe
2026-12-12T06:46:50+02:00, cutoff 2026-12-11T06:46:50+02:00;
end listdir re-check in same log 2026-12-12T06:46:51+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status121 audit PRESENT 48714 logs 1 scratch PRESENT;
release121 audit PRESENT 28826 logs 5 scratch ABSENT;
hangsynth110 audit ABSENT logs 5 scratch ABSENT;
shafix75 audit PRESENT 12215 logs 16 scratch ABSENT;
assets144 audit ABSENT logs 3 scratch PRESENT;
stockready26 audit PRESENT 8814 logs 5 scratch ABSENT;
push211 audit PRESENT 4612 logs 3 scratch ABSENT;
push210 audit PRESENT 4446 logs 3 scratch ABSENT;
phoneready24 audit PRESENT 10027 logs 7 scratch ABSENT;
tmpimage147 audit PRESENT 20792 logs 6 scratch ABSENT;
tmpimage148 audit ABSENT logs 1 scratch PRESENT;
PUSH_VARIANT_LIVE PUSH211;
ACTIVE_NAMES phase-assets144 phase-status121 phase-tmpimage148.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
2 of 7 briefed excl. own (assets144 present 3039 B, status121 present 5507 B; release121 no dir at snapshot, hangsynth110 no dir at snapshot, shafix75 no dir at snapshot, stockready26 no dir at snapshot, push211 no dir at snapshot, push211 is live variant).
Own `phase-tmpimage148` excluded from counts.
Churn TMPIMAGE147 probe (06:45:08) -> this probe scan (06:46:50):
`phase-assets144`, `phase-health147`, `phase-release122`, `phase-status121` dirs new at census snapshot vs TMPIMAGE147 census;
`phase-assets143`, `phase-hangsynth110`, `phase-push211`, `phase-release121`, `phase-shafix75`, `phase-status120` gone vs TMPIMAGE147 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS144 audit ABSENT at probe (logs 3, scratch PRESENT) and at endprobe (logs 3, scratch PRESENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 06:46:50 -> 06:46:51: none (29 -> 29 excl. own, listdir only, dir mtimes identical);
sibling snapshots unchanged at probe vs endprobe (identical sizes/log counts).

Disk watch: census-live DF_FREE_LIVE 7947882496 at probe
(census log). TMPIMAGE147 probe token 7954300928, TMPIMAGE146 probe token 7961772032, TMPIMAGE145 probe token 7967043584, TMPIMAGE144 probe token 7968624640, TMPIMAGE143 probe token 7971840000, TMPIMAGE142 probe token 7979261952, TMPIMAGE141 probe token 7990595584, TMPIMAGE140 probe token 7992934400 carried here in arithmetic.
Arithmetic: 7947882496-7954300928=-6418432
Arithmetic: 7947882496-7961772032=-13889536
Arithmetic: 7947882496-7967043584=-19161088
Arithmetic: 7947882496-7968624640=-20742144
Arithmetic: 7947882496-7971840000=-23957504
Arithmetic: 7947882496-7979261952=-31379456
Arithmetic: 7947882496-7990595584=-42713088
Arithmetic: 7947882496-7992934400=-45051904
Live free vs TMPIMAGE147 probe by -6418432 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7947882496 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7628191
- NONZERO_TOTAL_BYTES_DU 1366775215
- ALL_PHASE_DU_TOTAL 1367098046
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7947882496

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-147 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage148` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status121/release121/hangsynth110/shafix75/assets144/stockready26/push211 + own — assets144/status121 present scratch, live variant push211 when push210 probed for comparison);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-assets144/status121 briefed ACTIVE and present; phase-release121 briefed ACTIVE but no dir at snapshot; phase-hangsynth110 briefed ACTIVE but no dir at snapshot; phase-shafix75 briefed ACTIVE but no dir at snapshot; phase-stockready26 briefed ACTIVE but no dir at snapshot; phase-push211 briefed ACTIVE but no dir at snapshot; phase-release122/health147 new <24h ACTIVE-UNKNOWN, not briefed).

## Delta vs TMPIMAGE147

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE147:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE147 census scan: `phase-assets143`, `phase-hangsynth110`, `phase-push211`, `phase-release121`, `phase-shafix75`, `phase-status120`.
New at census snapshot scan: `phase-assets144`, `phase-health147`, `phase-release122`, `phase-status121`.
Phase dirs excl. own 31 -> 29 (-2; +4 new -6 gone = -2; scan snapshot and endprobe both 29).
Depth≤2 nonzero total 7711954 -> 7628191 (-83763; gone nonzero -96814,
new nonzero +13051 (phase-assets144 3039, phase-release122 4505, phase-status121 5507, plus zero health147),
guard/ipa/muperfect delta 0,
net -83763).
Arithmetic: 7628191-7711954=-83763
Arithmetic: 1366775215-1366858978=-83763
Arithmetic: 1367098046-1367181809=-83763
Arithmetic: 29-31=-2
Arithmetic: 7-8=-1
Arithmetic: 22-23=-1
Arithmetic: 26186+44738+4912+20978=96814
Arithmetic: 3039+4505+5507=13051
Arithmetic: 13051-96814=-83763
Arithmetic: 7711954-96814=7615140
Arithmetic: 7615140+13051=7628191
Arithmetic: 3039+11997+1668659+117808+5816676+4505+5507=7628191
Arithmetic: 3039+430722241+929689528+117808+6232587+4505+5507=1366775215
Arithmetic: 1366775215+322831=1367098046
Arithmetic: 1668659+11997+5816676=7497332
Arithmetic: 7497332+117808=7615140
Arithmetic: 7615140+0=7615140
Arithmetic: 1366644356+117808=1366762164
DU nonzero total 1366858978 -> 1366775215 (-83763). All-phase du
total 1367181809 -> 1367098046 (-83763). Zero count 23 -> 22
(depth≤2; gone zero push211/shafix75, new zero health147, new nonzero assets144/release122/status121, gone nonzero assets143/hangsynth110/release121/status120).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS144 audit ABSENT at probe and endprobe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 06:46:50. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets144 | 3039 | 3039 | 1 | 2026-12-12T06:46:07+02:00 | 2026-12-12T06:46:07+02:00 | ACTIVE (briefed, 0.012h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 15.167h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.663h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-health147 | 0 | 0 | 0 | 2026-12-12T06:46:42+02:00 | 2026-12-12T06:46:42+02:00 | ZERO (ACTIVE-UNKNOWN <24h; new, not briefed) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.068h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.667h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-release122 | 4505 | 4505 | 1 | 2026-12-12T06:46:44+02:00 | 2026-12-12T06:46:44+02:00 | ACTIVE-UNKNOWN (<24h, 0.002h; new, not briefed) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status121 | 5507 | 5507 | 1 | 2026-12-12T06:45:49+02:00 | 2026-12-12T06:45:49+02:00 | ACTIVE (briefed, 0.017h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release121 no dir at snapshot scan; tmp/phase-hangsynth110 no dir at snapshot scan; tmp/phase-shafix75 no dir at snapshot scan; tmp/phase-stockready26 no dir at snapshot scan; tmp/phase-push211 no dir at snapshot scan (live variant PUSH211, push210 probed scratch ABSENT).
Endprobe churn: none 29 -> 29 excl. own (listdir only, mtimes identical); sibling snapshots identical probe vs endprobe.
ASSETS144 sibling audit ABSENT at probe and at endprobe (logs 3, scratch PRESENT at both); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
2 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7628191 B; nonzero `du -sb` total
1366775215 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367098046 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (11.690h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.068h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(8.833h old); touch newest 2026-12-11T19:50:13+02:00 (10.944h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T06:46:50+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE147/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T06:46:50+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE147 tokens
(untouched vs TMPIMAGE147); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.663 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 15.167 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.667 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T06:46:50+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.663h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 15.167h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.667h remaining). Live depth≤2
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
status121/release121/hangsynth110/shafix75/assets144/stockready26/push211/tmpimage148 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE147 hours 13.691/15.196/13.695 at
its probe, TMPIMAGE146 hours 13.714/15.218/13.718, TMPIMAGE145 hours 13.739/15.243/13.742, TMPIMAGE144 hours 13.761/15.266/13.765, TMPIMAGE143 hours 13.784/15.289/13.788, TMPIMAGE142 hours 13.812/15.316/13.816 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage148.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7628191,
NONZERO_TOTAL_BYTES_DU 1366775215, ALL_PHASE_DU_TOTAL 1367098046,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.663/15.167/13.667,
prior 13.691/15.196/13.695,
prior 13.714/15.218/13.718,
prior 13.739/15.243/13.742,
prior 13.761/15.266/13.765,
prior 13.784/15.289/13.788,
prior 13.812/15.316/13.816,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status121
tmp/phase-release121 tmp/phase-hangsynth110
tmp/phase-shafix75 tmp/phase-assets144
tmp/phase-stockready26 tmp/phase-push211
tmp/phase-tmpimage148
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-release122 tmp/phase-push210,
tmp/stockxbl/xbl.elf,
delta arithmetic 7628191-7711954=-83763,
1366775215-1366858978=-83763, 1367098046-1367181809=-83763,
29-31=-2, 7-8=-1, 22-23=-1,
7947882496, 7954300928, 7961772032, 7967043584, 7968624640, 7971840000, 7979261952, 7990595584, 7992934400,
-83763, 96814, 13051, 3039, 4505, 5507, 26186, 44738, 4912, 20978, 7615140, -6418432, -13889536, -19161088, -20742144, -23957504, -31379456, -42713088, -45051904, 11.068, 10.944, 8.833, 11.690,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage148-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage148/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage148-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage148-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage148-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage148-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage148.py`,
`logs/phase-tmpimage148-*.log`.
