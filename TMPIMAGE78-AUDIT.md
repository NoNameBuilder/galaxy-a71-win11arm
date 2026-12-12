# TMPIMAGE78 audit — `tmp/phase-*` census #78 (REPORT ONLY)

Lane TMPIMAGE78. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs; Deep walk
indicator not collected this lane per depth≤2 cap, `du -sb`
captures below-depth2 bytes). Scratch only
`tmp/phase-tmpimage78/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage78-*.log`. Harness:
`scripts/test-tmpimage78.py`.

Sources read: `TMPIMAGE77-AUDIT.md` (28 dirs excl. own, 6 nonzero
7624004 B depth≤2 / 1366771028 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 15.711h /
drivers2 17.215h / pack10 15.715h remaining at its probe, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS81-AUDIT.md` sibling
snapshot-or-absent (PRESENT 18089 B at census probe below, logs 8,
scratch ABSENT; carried DF tokens TMPIMAGE77 probe 8362643456,
ASSETS81 start 8364392448, ASSETS81 end 8364212224, TMPIMAGE76 probe
8373923840, TMPIMAGE75 probe 8371216384, TMPIMAGE74 probe
8383438848, ASSETS79 start 8383721472),
live `tmp/` listdir + census log.
Primary evidence: `logs/phase-tmpimage78-census.log` (probe
2026-12-12T04:45:10+02:00, cutoff 2026-12-11T04:45:10+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
status74 audit PRESENT 49511 logs 1 scratch PRESENT;
release65 audit PRESENT 30186 logs 0 scratch ABSENT;
assets81 audit PRESENT 18089 logs 8 scratch ABSENT;
stocksess11 audit PRESENT 11201 logs 0 scratch ABSENT;
hangsynth65 audit ABSENT logs 5 scratch ABSENT;
shafix61 audit PRESENT 6563 logs 7 scratch ABSENT;
push167 audit PRESENT 3877 logs 3 scratch ABSENT;
tmpimage78 audit ABSENT logs 1 scratch PRESENT;
tmpimage77 audit PRESENT 20112 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status74 phase-release65 phase-assets81
phase-stocksess11 phase-hangsynth65 phase-shafix61
phase-push167 phase-tmpimage78.
Briefed-ACTIVE present as `phase-*` dir at census snapshot:
1 of 7 briefed excl. own (status74 0 ACTIVE briefed zero;
release65/assets81/stocksess11/hangsynth65/shafix61/push167
no dir at snapshot; audits present for
status74/release65/assets81/stocksess11/shafix61/push167, absent for
hangsynth65/tmpimage78, as above).
Own `phase-tmpimage78` excluded from counts.
Churn TMPIMAGE77 probe (04:43:58) -> this probe (04:45:10):
`phase-assets81` 2645 B dir gone;
`phase-hangsynth65` 0 B dir gone;
`phase-push167` 6219 B dir gone;
new `phase-status74` 0 B (ACTIVE briefed zero).
Churn volatile during census minutes — snapshot only.

Disk watch: census-live DF_FREE_LIVE 8367316992 at probe
(census log). TMPIMAGE77 probe token 8362643456, ASSETS81 start
token 8364392448, ASSETS81 end token 8364212224, TMPIMAGE76 probe
token 8373923840, TMPIMAGE75 probe token 8371216384, TMPIMAGE74
probe token 8383438848, ASSETS79 start token 8383721472 carried
here in arithmetic (older tokens in TMPIMAGE77).
Arithmetic: 8367316992-8362643456=4673536
Arithmetic: 8367316992-8364392448=2924544
Arithmetic: 8367316992-8364212224=3104768
Arithmetic: 8367316992-8373923840=-6606848
Arithmetic: 8367316992-8371216384=-3899392
Arithmetic: 8367316992-8383438848=-16121856
Arithmetic: 8367316992-8383721472=-16404480
Live free above TMPIMAGE77 probe by 4673536 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8367316992 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 26
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7615140
- NONZERO_TOTAL_BYTES_DU 1366762164
- ALL_PHASE_DU_TOTAL 1367084995
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-77 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2, and briefed `phase-status74` 0). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage78` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status74/release65/assets81/
stocksess11/hangsynth65/shafix61/push167 + own — present as dir at snapshot: status74 0
ACTIVE briefed zero);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa,
not briefed ACTIVE this lane; assets81/hangsynth65/push167
gone vs TMPIMAGE77, status74
ACTIVE briefed new).

## Delta vs TMPIMAGE77

Guard trio + `phase-ipa` + `phase-muperfect`
unchanged at depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE77:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE77 snapshot: `tmp/phase-assets81` 2645,
`tmp/phase-hangsynth65` 0, `tmp/phase-push167` 6219.
New at census snapshot: `phase-status74` 0 (ACTIVE briefed zero).
Phase dirs excl. own 28 -> 26 (+1 new -3 gone).
Depth≤2 nonzero total 7624004 -> 7615140 (-8864; gone assets81
-2645, gone hangsynth65 -0, gone push167 -6219, new status74
+0, net -8864).
Arithmetic: 2645+6219=8864
Arithmetic: 2645+0+6219=8864
Arithmetic: 8864-8864=0
Arithmetic: 7615140-7624004=-8864
Arithmetic: 1366762164-1366771028=-8864
Arithmetic: 1367084995-1367093859=-8864
Arithmetic: 26-28=-2
Arithmetic: 4-6=-2
Arithmetic: 22-22=0
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
DU nonzero total 1366771028 -> 1366762164 (-8864). All-phase du
total 1367093859 -> 1367084995 (-8864). Zero count 22 -> 22
(depth≤2; gone zero hangsynth65, new zero status74, gone nonzero
assets81/push167).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 04:45:10. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 17.195h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 15.691h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.040h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 15.695h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-status74 | 0 | 0 | 0 | 2026-12-12T04:44:08+02:00 | 2026-12-12T04:44:08+02:00 | ACTIVE briefed zero (briefed in-flight, ZERO depth≤2) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Totals: PHASE_DIRS_EXCL_OWN 26 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
status74 at snapshot).
Nonzero depth≤2 total 7615140 B; nonzero `du -sb` total
1366762164 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367084995 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00; oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.040h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(6.805h old); every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T04:45:10+02:00. All `du -sb` rc0, no
timeout/partial (DU_PARTIALS []).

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

Carried from TMPIMAGE77/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 04:45:10 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE77 tokens
(untouched vs TMPIMAGE77); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 15.691 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 17.195 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 15.695 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T04:45:10+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 15.691h), before
2026-12-12T21:56:52+02:00 (drivers2, 17.195h), and before
2026-12-12T20:26:51+02:00 (pack10, 15.695h). Live depth≤2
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
status74/release65/assets81/stocksess11/hangsynth65/shafix61/push167/tmpimage78 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE77 hours 15.711/17.215/15.715 at
its probe carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage78.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 26, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7615140,
NONZERO_TOTAL_BYTES_DU 1366762164, ALL_PHASE_DU_TOTAL 1367084995,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 15.691/17.195/15.695,
prior 15.711/17.215/15.715,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status74
tmp/phase-release65 tmp/phase-assets81
tmp/phase-stocksess11 tmp/phase-hangsynth65
tmp/phase-shafix61 tmp/phase-push167
tmp/phase-tmpimage78 tmp/phase-tmpimage77
tmp/phase-fd10 tmp/phase-drivers2
tmp/phase-pack10 tmp/phase-ipa tmp/phase-assets81
tmp/phase-hangsynth65 tmp/phase-push167
tmp/stockxbl/xbl.elf,
delta arithmetic 7615140-7624004=-8864,
1366762164-1366771028=-8864, 1367084995-1367093859=-8864,
26-28=-2, 4-6=-2, 22-22=0,
2645+6219=8864, 2645+0+6219=8864,
8367316992, 8362643456, 8373923840, 8371216384, 8383438848, 8383721472, 8364392448, 8364212224,
49511, 30186, 18089, 11201, 6563, 3877, 20112, 2645, 6219, 8864, -8864,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage78-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage78/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage78-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage78-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage78-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage78-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage78.py`,
`logs/phase-tmpimage78-*.log`.
