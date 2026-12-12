# TMPIMAGE254 audit — `tmp/phase-*` census #254 (REPORT ONLY)
Lane TMPIMAGE254. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage254/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage254-*.log`.
Harness: `scripts/test-tmpimage254.py`.
Sources read: `TMPIMAGE253-AUDIT.md` (31 dirs excl. own scan, 5 nonzero
  7618044 B depth≤2 / 1366765068 B du, 26 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 10.016h /
  drivers2 11.520h / pack10 10.020h remaining then at
  2026-12-12T10:25:39+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS243-AUDIT.md` sibling
  snapshot-or-absent (ABSENT at probe below, logs 0, scratch False).
Primary evidence: `logs/phase-tmpimage254-census.log` (probe
  2026-12-12T10:28:23+02:00, cutoff 2026-12-11T10:28:23+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
  logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status189 audit ABSENT logs 2 scratch True;
release216 audit PRESENT 30602 logs 2 scratch True;
hangsynth175 audit ABSENT logs 1 scratch True;
health233 audit PRESENT 15394 logs 19 scratch False;
assets243 audit ABSENT logs 0 scratch False;
stocksess46 audit PRESENT 15676 logs 2 scratch True;
push286 audit PRESENT 5091 logs 8 scratch False;
tmpimage254 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status189 phase-release216 phase-hangsynth175 phase-health233 phase-assets243 phase-stocksess46 phase-push286 phase-tmpimage254.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 4 of 7 briefed slots excl. own (phase-hangsynth175, phase-release216, phase-status189, phase-stocksess46 present; phase-assets243, phase-health233, phase-push286 no dir at snapshot).
Own `phase-tmpimage254` excluded from counts.
Churn TMPIMAGE253 probe (2026-12-12T10:25:39+02:00) -> this probe scan (2026-12-12T10:28:23+02:00):
`phase-assets242`, `phase-hangsynth174`, `phase-release215`, `phase-shafix92`, `phase-status188` dirs gone vs TMPIMAGE253 census scan;
`phase-hangsynth175`, `phase-release216`, `phase-status189`, `phase-stocksess46` dirs new at census snapshot scan vs TMPIMAGE253 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS243 audit ABSENT at probe (logs 0, scratch False; snapshot only, may churn after probe).
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 30 -> 30 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 7267647488 at probe
(census log). TMPIMAGE253 probe token 7280447488.
Arithmetic: 7267647488-7280447488=-12800000
Arithmetic: 7267565568-7280439296=-12873728
Arithmetic: 7267647488-7280439296=-12791808
Arithmetic: 7267565568-7280447488=-12881920
Arithmetic: 7267647488-7267565568=81920
Arithmetic: 7622103-7618044=4059
Arithmetic: 1366769127-1366765068=4059
Arithmetic: 1367091958-1367087899=4059
Arithmetic: 30-31=-1
Arithmetic: 6-5=1
Arithmetic: 24-26=-2
Arithmetic: 3462+3501-2904=4059
Arithmetic: 11997+1668659+3462+3501+117808+5816676=7622103
Arithmetic: 430722241+929689528+3462+3501+117808+6232587=1366769127
Arithmetic: 1366769127+322831=1367091958
Arithmetic: 430722241+929689528=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE253 probe by -12800000 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7267647488 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7622103
- NONZERO_TOTAL_BYTES_DU 1366769127
- ALL_PHASE_DU_TOTAL 1367091958
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7267647488
- DF_FREE_END 7267565568

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-253 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage254` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status189/release216/hangsynth175/health233/assets243/stocksess46/push286 + own — tmp/phase-status189 tmp/phase-release216 tmp/phase-hangsynth175 tmp/phase-health233 tmp/phase-assets243 tmp/phase-stocksess46 tmp/phase-push286 tmp/phase-tmpimage254 — 4 of 7 briefed present at snapshot scan: hangsynth175, release216, status189, stocksess46);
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

## Delta vs TMPIMAGE253

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE253:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE253 census scan: `phase-assets242` (2904 nonzero), `phase-hangsynth174`, `phase-release215`, `phase-shafix92`, `phase-status188`.
New at census snapshot scan: `phase-hangsynth175` (0), `phase-release216` (3462 nonzero), `phase-status189` (3501 nonzero), `phase-stocksess46` (0).
Phase dirs excl. own 31 -> 30 (-1; +4 new (hangsynth175, release216, status189, stocksess46) -5 gone (assets242, hangsynth174, release215, shafix92, status188) = -1; scan snapshot 30, census end 30).
Depth≤2 nonzero total 7618044 -> 7622103 (+4059; new nonzero +6963 (release216 3462 + status189 3501),
gone nonzero -2904 (assets242),
new zero +2 dirs (hangsynth175, stocksess46),
gone zero -4 dirs (hangsynth174, release215, shafix92, status188; net zero -2, net nonzero +1),
guard/ipa/muperfect delta 0,
net +4059).
DU nonzero total 1366765068 -> 1366769127 (+4059). All-phase du
total 1367087899 -> 1367091958 (+4059). Zero count 26 -> 24
(depth≤2; new zero hangsynth175/stocksess46, new nonzero release216/status189, gone nonzero assets242, gone zero hangsynth174/release215/shafix92/status188).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS243 audit ABSENT at probe (logs 0, scratch False at census snapshot); snapshot-or-absent recorded, sibling may churn after. TMPIMAGE253 audit PRESENT (see prior census). Status189 audit ABSENT at probe; release216 PRESENT at probe (30602); hangsynth175 ABSENT at probe; health233 PRESENT at probe (15394), assets243 ABSENT at probe; stocksess46 PRESENT at probe (15676); push286 PRESENT at probe (5091). Endprobe churn 0 (30 -> 30).
Briefed-ACTIVE absent dirs at scan: tmp/phase-assets243, tmp/phase-health233, tmp/phase-push286 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-hangsynth175, tmp/phase-release216, tmp/phase-status189, tmp/phase-stocksess46.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T10:28:23+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.204h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 3.273h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.574h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.821h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.510h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 11.475h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 9.971h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.480h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.479h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.478h) |
| tmp/phase-hangsynth175 | 0 | 0 | 0 | 2026-12-12T10:27:58+02:00 | 2026-12-12T10:27:58+02:00 | ZERO ACTIVE briefed (<24h, 0.007h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.478h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 14.760h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.473h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.474h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 11.472h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 9.974h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.125h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.023h) |
| tmp/phase-release216 | 3462 | 3462 | 1 | 2026-12-12T10:27:08+02:00 | 2026-12-12T10:27:08+02:00 | ACTIVE briefed nonzero (<24h, 0.021h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.424h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.424h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.424h) |
| tmp/phase-status189 | 3501 | 3501 | 1 | 2026-12-12T10:27:43+02:00 | 2026-12-12T10:27:43+02:00 | ACTIVE briefed nonzero (<24h, 0.011h) |
| tmp/phase-stocksess46 | 0 | 0 | 0 | 2026-12-12T10:27:52+02:00 | 2026-12-12T10:27:52+02:00 | ZERO ACTIVE briefed (<24h, 0.009h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.423h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.636h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.024h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.124h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.433h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-assets243, tmp/phase-health233, tmp/phase-push286 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-hangsynth175, tmp/phase-release216, tmp/phase-status189, tmp/phase-stocksess46.
Endprobe churn: scan 30 -> census end 30 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS243 sibling audit ABSENT at probe (logs 0, scratch False at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 4 of 7 briefed slots excl. own at snapshot scan; census end 30 excl. own).
Nonzero depth≤2 total 7622103 B; nonzero `du -sb` total
1366769127 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367091958 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (15.382h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (14.760h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(12.525h old); touch newest 2026-12-11T19:50:13+02:00 (14.636h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T10:28:23+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE253/TMPIMAGE252/TMPRECLAIM1, re-timed live
at probe 2026-12-12T10:28:23+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE253 tokens
(untouched vs TMPIMAGE253); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 9.971 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 11.475 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 9.974 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T10:28:23+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 9.971h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 11.475h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 9.974h remaining). Live depth≤2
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
status189/release216/hangsynth175/health233/assets243/stocksess46/push286/tmpimage254 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
pack10 guard 20:26:51, checkfix 20:39:06, winhostspec 21:20:57, drivers2 guard 21:56:52) —
re-census then. Prior TMPIMAGE253 hours 10.016/11.520/10.020 at its probe, TMPIMAGE252 hours 10.057/11.562/10.061 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage254.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7622103,
NONZERO_TOTAL_BYTES_DU 1366769127, ALL_PHASE_DU_TOTAL 1367091958,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 9.971/11.475/9.974,
prior 10.016/11.520/10.020,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status189
tmp/phase-release216 tmp/phase-hangsynth175
tmp/phase-health233 tmp/phase-assets243
tmp/phase-stocksess46 tmp/phase-push286
tmp/phase-tmpimage254
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7622103-7618044=4059,
1366769127-1366765068=4059, 1367091958-1367087899=4059,
30-31=-1, 6-5=1, 24-26=-2,
7267647488, 7280447488, 7267565568, 7280439296,
-12800000, -12873728, -12791808, -12881920, 81920, 4059, 3462, 3501, 2904, 30602, 15394, 15676, 5091, 15.382, 14.760, 14.636, 12.525,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage254-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage254/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage254-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage254-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage254-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage254-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage254.py`,
`logs/phase-tmpimage254-*.log`.
