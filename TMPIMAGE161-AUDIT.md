# TMPIMAGE161 audit — `tmp/phase-*` census #161 (REPORT ONLY)

Lane TMPIMAGE161. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage161/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage161-*.log`.
Harness: `scripts/test-tmpimage161.py`.

Sources read: `TMPIMAGE160-AUDIT.md` (29 dirs excl. own, 6 nonzero
7618437 B depth≤2 / 1366765461 B du, 23 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 13.359h /
drivers2 14.863h / pack10 13.363h remaining then at
2026-12-12T07:05:05+02:00 probe 2026-12-12T07:05:05+02:00, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS155-AUDIT.md` sibling
snapshot-or-absent (ABSENT at probe and at endprobe this lane,
logs 0, scratch PRESENT at census scan; see below).
Primary evidence: `logs/phase-tmpimage161-census.log` (probe
2026-12-12T07:06:33+02:00, cutoff 2026-12-11T07:06:33+02:00;
end listdir re-check in same log 2026-12-12T07:06:34+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status129 audit ABSENT logs 1 scratch PRESENT;
release134 audit ABSENT logs 0 scratch ABSENT;
hangsynth118 audit ABSENT logs 1 scratch PRESENT;
health157 audit ABSENT logs 15 scratch PRESENT;
assets155 audit ABSENT logs 0 scratch PRESENT;
devsess27 audit PRESENT 18843 logs 4 scratch ABSENT;
push219 audit ABSENT logs 1 scratch PRESENT;
tmpimage161 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status129 phase-release134 phase-hangsynth118 phase-health157 phase-assets155 phase-devsess27 phase-push219 phase-tmpimage161.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
5 of 7 briefed slots excl. own (assets155 present 0 B, hangsynth118 present 0 B, health157 present 0 B, push219 present 1886 B, status129 present 0 B; release134/devsess27 no dir at snapshot).
Own `phase-tmpimage161` excluded from counts.
Churn TMPIMAGE160 probe (07:05:05) -> this probe scan (07:06:33):
`phase-assets155`, `phase-hangsynth118`, `phase-health157`, `phase-push219`, `phase-status129` dirs new at census snapshot vs TMPIMAGE160 census;
`phase-assets154`, `phase-hangsynth117`, `phase-push218`, `phase-status128` gone vs TMPIMAGE160 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS155 audit ABSENT at probe (logs 0, scratch PRESENT) and at endprobe (logs 0, scratch PRESENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:06:33 -> 07:06:34: dir list none (30 -> 30 excl. own, listdir only, no new/gone);
sibling snapshots identical at probe vs endprobe for status129/release134/hangsynth118/health157/assets155/devsess27/push219/tmpimage161 (audit/logs/scratch identical).

Disk watch: census-live DF_FREE_LIVE 7876157440 at probe
(census log). TMPIMAGE160 probe token 7876366336, TMPIMAGE159 probe token 7886258176, TMPIMAGE158 probe token 7891591168, TMPIMAGE157 probe token 7893991424, TMPIMAGE156 probe token 7903961088, TMPIMAGE155 probe token 7908208640, TMPIMAGE154 probe token 7909314560, TMPIMAGE153 probe token 7908319232, TMPIMAGE152 probe token 7922634752, TMPIMAGE151 probe token 7930617856, TMPIMAGE150 probe token 7932739584, TMPIMAGE149 probe token 7938396160, TMPIMAGE148 probe token 7947882496, TMPIMAGE147 probe token 7954300928, TMPIMAGE146 probe token 7961772032, TMPIMAGE145 probe token 7967043584, TMPIMAGE144 probe token 7968624640, TMPIMAGE143 probe token 7971840000, TMPIMAGE142 probe token 7979261952, TMPIMAGE141 probe token 7990595584, TMPIMAGE140 probe token 7992934400 carried here in arithmetic.
Arithmetic: 7876157440-7876366336=-208896
Arithmetic: 7876157440-7886258176=-10100736
Arithmetic: 7876157440-7891591168=-15433728
Arithmetic: 7876157440-7893991424=-17833984
Arithmetic: 7876157440-7903961088=-27803648
Arithmetic: 7876157440-7908208640=-32051200
Arithmetic: 7876157440-7909314560=-33157120
Arithmetic: 7876157440-7908319232=-32161792
Arithmetic: 7876157440-7922634752=-46477312
Arithmetic: 7876157440-7930617856=-54460416
Arithmetic: 7876157440-7932739584=-56582144
Arithmetic: 7876157440-7938396160=-62238720
Arithmetic: 7876157440-7947882496=-71725056
Arithmetic: 7876157440-7954300928=-78143488
Arithmetic: 7876157440-7961772032=-85614592
Arithmetic: 7876157440-7967043584=-90886144
Arithmetic: 7876157440-7968624640=-92467200
Arithmetic: 7876157440-7971840000=-95682560
Arithmetic: 7876157440-7979261952=-103104512
Arithmetic: 7876157440-7990595584=-114438144
Arithmetic: 7876157440-7992934400=-116776960
Live free vs TMPIMAGE160 probe by -208896 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7876157440 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 25
- NONZERO_TOTAL_BYTES_DEPTH2 7617026
- NONZERO_TOTAL_BYTES_DU 1366764050
- ALL_PHASE_DU_TOTAL 1367086881
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7876157440

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-160 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (25; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage161` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status129/release134/hangsynth118/health157/assets155/devsess27/push219 + own — assets155/hangsynth118/health157/push219/status129 present scratch, release134/devsess27 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-status129 briefed ACTIVE and present; phase-release134 briefed ACTIVE but no dir at snapshot; phase-hangsynth118 briefed ACTIVE and present; phase-health157 briefed ACTIVE and present; phase-assets155 briefed ACTIVE and present; phase-devsess27 briefed ACTIVE but no dir at snapshot; phase-push219 briefed ACTIVE and present).

## Delta vs TMPIMAGE160

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE160:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE160 census scan: `phase-assets154`, `phase-hangsynth117`, `phase-push218`, `phase-status128`.
New at census snapshot scan: `phase-assets155`, `phase-hangsynth118`, `phase-health157`, `phase-push219`, `phase-status129`.
Changed: none continuing (guard/ipa/muperfect unchanged; push219 new 1886 B replaces push218 gone 272 B).
Phase dirs excl. own 29 -> 30 (+1; +5 new -4 gone = +1; scan snapshot 30, endprobe 30).
Depth≤2 nonzero total 7618437 -> 7617026 (-1411; gone nonzero -3297 (phase-assets154 3025 + phase-push218 272),
new nonzero +1886 (phase-push219 1886, plus zero assets155/hangsynth118/health157/status129),
guard/ipa/muperfect delta 0,
net -1411).
Arithmetic: 7617026-7618437=-1411
Arithmetic: 1366764050-1366765461=-1411
Arithmetic: 1367086881-1367088292=-1411
Arithmetic: 30-29=1
Arithmetic: 5-6=-1
Arithmetic: 25-23=2
Arithmetic: 3025+272=3297
Arithmetic: 3297-1886=1411
Arithmetic: 7618437-3297=7615140
Arithmetic: 7615140+1886=7617026
Arithmetic: 11997+1668659+117808+5816676+1886=7617026
Arithmetic: 430722241+929689528+117808+6232587+1886=1366764050
Arithmetic: 1366764050+322831=1367086881
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+1886=1366764050
DU nonzero total 1366765461 -> 1366764050 (-1411). All-phase du
total 1367088292 -> 1367086881 (-1411). Zero count 23 -> 25
(depth≤2; gone nonzero assets154/push218 + gone zero hangsynth117/status128, new zero assets155/hangsynth118/health157/status129, new nonzero push219).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS155 audit ABSENT at probe and endprobe; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:06:33. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.841h) |
| tmp/phase-assets155 | 0 | 0 | 0 | 2026-12-12T07:06:18+02:00 | 2026-12-12T07:06:18+02:00 | ZERO (ACTIVE briefed (<24h, 0.004h; new)) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.210h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.457h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.146h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.839h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.334h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.116h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.116h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.115h) |
| tmp/phase-hangsynth118 | 0 | 0 | 0 | 2026-12-12T07:06:08+02:00 | 2026-12-12T07:06:08+02:00 | ZERO (ACTIVE briefed (<24h, 0.007h; new)) |
| tmp/phase-health157 | 0 | 0 | 0 | 2026-12-12T07:06:01+02:00 | 2026-12-12T07:06:01+02:00 | ZERO (ACTIVE briefed (<24h, 0.009h; new)) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.114h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.396h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.109h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.110h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.108h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.338h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.762h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.660h) |
| tmp/phase-push219 | 1886 | 1886 | 1 | 2026-12-12T07:06:07+02:00 | 2026-12-12T07:06:07+02:00 | ACTIVE briefed (<24h, 0.007h; new) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.061h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.060h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.060h) |
| tmp/phase-status129 | 0 | 0 | 0 | 2026-12-12T07:05:48+02:00 | 2026-12-12T07:05:48+02:00 | ZERO (ACTIVE briefed (<24h, 0.013h; new)) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.059h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.272h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.660h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.760h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.070h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release134 tmp/phase-devsess27 no dir at snapshot scan.
Endprobe churn: none 30 -> 30 excl. own (listdir only); sibling snapshots identical probe vs endprobe.
ASSETS155 sibling audit ABSENT at probe and at endprobe (logs 0, scratch PRESENT at both); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 25 depth≤2; briefed-ACTIVE dirs present
5 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7617026 B; nonzero `du -sb` total
1366764050 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367086881 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.019h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.396h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.161h old); touch newest 2026-12-11T19:50:13+02:00 (11.272h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:06:33+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE160/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:06:33+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE160 tokens
(untouched vs TMPIMAGE160); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.334 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.839 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.338 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:06:33+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.334h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.839h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.338h remaining). Live depth≤2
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
status129/release134/hangsynth118/health157/assets155/devsess27/push219/tmpimage161 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE160 hours 13.359/14.863/13.363 at
its probe, TMPIMAGE159 hours 13.383/14.887/13.386, TMPIMAGE158 hours 13.409/14.913/13.413, TMPIMAGE157 hours 13.434/14.938/13.438, TMPIMAGE156 hours 13.459/14.963/13.463, TMPIMAGE155 hours 13.490/14.994/13.494, TMPIMAGE154 hours 13.511/15.015/13.515, TMPIMAGE153 hours 13.542/15.046/13.546, TMPIMAGE152 hours 13.565/15.069/13.569, TMPIMAGE151 hours 13.590/15.094/13.594, TMPIMAGE150 hours 13.616/15.120/13.620, TMPIMAGE149 hours 13.636/15.140/13.640, TMPIMAGE148 hours 13.663/15.167/13.667, TMPIMAGE147 hours 13.691/15.196/13.695, TMPIMAGE146 hours 13.714/15.218/13.718, TMPIMAGE145 hours 13.739/15.243/13.742, TMPIMAGE144 hours 13.761/15.266/13.765, TMPIMAGE143 hours 13.784/15.289/13.788, TMPIMAGE142 hours 13.812/15.316/13.816 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage161.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 25 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7617026,
NONZERO_TOTAL_BYTES_DU 1366764050, ALL_PHASE_DU_TOTAL 1367086881,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.334/14.839/13.338,
prior 13.359/14.863/13.363,
prior 13.383/14.887/13.386,
prior 13.409/14.913/13.413,
prior 13.434/14.938/13.438,
prior 13.459/14.963/13.463,
prior 13.490/14.994/13.494,
prior 13.511/15.015/13.515,
prior 13.542/15.046/13.546,
prior 13.565/15.069/13.569,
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
ACTIVE dirname tokens tmp/phase-status129
tmp/phase-release134 tmp/phase-hangsynth118
tmp/phase-health157 tmp/phase-assets155
tmp/phase-devsess27 tmp/phase-push219
tmp/phase-tmpimage161
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets154
tmp/phase-hangsynth117 tmp/phase-push218 tmp/phase-status128,
tmp/stockxbl/xbl.elf,
delta arithmetic 7617026-7618437=-1411,
1366764050-1366765461=-1411, 1367086881-1367088292=-1411,
30-29=1, 5-6=-1, 25-23=2,
7876157440, 7876366336, 7886258176, 7891591168, 7893991424, 7903961088, 7908208640, 7909314560, 7908319232, 7922634752, 7930617856, 7932739584, 7938396160, 7947882496, 7954300928, 7961772032, 7967043584, 7968624640, 7971840000, 7979261952, 7990595584, 7992934400,
1411, 3297, 1886, -208896,
12.019, 11.396, 11.272, 9.161,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage161-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage161/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage161-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage161-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage161-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage161-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage161.py`,
`logs/phase-tmpimage161-*.log`.
