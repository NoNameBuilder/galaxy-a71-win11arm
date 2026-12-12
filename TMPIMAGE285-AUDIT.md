# TMPIMAGE285 audit — `tmp/phase-*` census #285 (REPORT ONLY)
Lane TMPIMAGE285. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage285/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage285-*.log`.
Harness: `scripts/test-tmpimage285.py`.
Sources read: `TMPIMAGE284-AUDIT.md` (30 dirs excl. own scan, 5 nonzero
7618896 B depth≤2 / 1366765920 B du, 25 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 7.964h /
drivers2 9.469h / pack10 7.968h remaining then at
2026-12-12T12:28:45+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B; DF_FREE_LIVE 6545985536 at TMPIMAGE284),
`ASSETS272-AUDIT.md` sibling snapshot-or-absent PRESENT 22970 at probe below (logs 4, scratch True).
Primary evidence: `logs/phase-tmpimage285-census.log` (probe
2026-12-12T12:30:43+02:00, cutoff 2026-12-11T12:30:43+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status207 audit PRESENT 56705 logs 2 scratch True;
release248 audit ABSENT logs 1 scratch False;
hangsynth194 audit ABSENT logs 0 scratch False;
health263 audit PRESENT 18232 logs 17 scratch True;
assets272 audit PRESENT 22970 logs 4 scratch True;
stocksess53 audit ABSENT logs 1 scratch True;
push305 audit PRESENT 4335 logs 8 scratch False;
tmpimage285 audit ABSENT logs 1 scratch True (own census log at probe).
ACTIVE_NAMES phase-status207 phase-release248 phase-hangsynth194 phase-health263 phase-assets272 phase-stocksess53 phase-push305 phase-tmpimage285.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed slots excl. own (phase-status207, phase-health263, phase-assets272, phase-stocksess53 present; phase-release248, phase-hangsynth194, phase-push305 no dir at snapshot).
Own `phase-tmpimage285` excluded from counts.
Churn TMPIMAGE284 probe (2026-12-12T12:28:45+02:00) -> this probe scan (2026-12-12T12:30:43+02:00):
`phase-assets272`, `phase-health263`, `phase-status207`, `phase-stocksess53` dirs new at census snapshot scan vs TMPIMAGE284 census scan;
`phase-assets271`, `phase-push305`, `phase-release247`, `phase-stockready54` dirs gone vs TMPIMAGE284 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS272 audit PRESENT 22970 at probe (logs 4, scratch True); sibling snapshot recorded.
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 30 -> 30 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 6519803904 at probe
(census log). TMPIMAGE284 probe token 6545985536.
DF_FREE_END 6519803904 at census end (churn during census).
Arithmetic: 7619498-7618896=602
Arithmetic: 1366766522-1366765920=602
Arithmetic: 1367089353-1367088751=602
Arithmetic: 30-30=0
Arithmetic: 6-5=1
Arithmetic: 24-25=-1
Arithmetic: 2993+1365-3756=602
Arithmetic: 1668659+11997+5816676+117808+2993+1365=7619498
Arithmetic: 929689528+430722241+6232587+117808+2993+1365=1366766522
Arithmetic: 1366766522+322831=1367089353
Arithmetic: 1366644356+117808=1366762164
Arithmetic: 1366762164+2993=1366765157
Arithmetic: 1366765157+1365=1366766522
Arithmetic: 6519803904-6545985536=-26181632
Arithmetic: 6519803904-6519803904=0
Arithmetic: 7.964-7.932=0.032
Arithmetic: 9.469-9.436=0.033
Arithmetic: 7.968-7.936=0.032
Live free vs TMPIMAGE284 probe by -26181632 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
6519803904 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7619498
- NONZERO_TOTAL_BYTES_DU 1366766522
- ALL_PHASE_DU_TOTAL 1367089353
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 6519803904
- DF_FREE_END 6519803904

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-284 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage285` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status207/release248/hangsynth194/health263/assets272/stocksess53/push305 + own — tmp/phase-status207 tmp/phase-release248 tmp/phase-hangsynth194 tmp/phase-health263 tmp/phase-assets272 tmp/phase-stocksess53 tmp/phase-push305 tmp/phase-tmpimage285 — 4 of 7 briefed present at snapshot scan: status207, health263, assets272, stocksess53);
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

## Delta vs TMPIMAGE284

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE284:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
New at census snapshot scan: `phase-assets272` (2993 nonzero, ACTIVE briefed), `phase-health263` (0 zero, ACTIVE briefed), `phase-status207` (0 zero, ACTIVE briefed), `phase-stocksess53` (1365 nonzero, ACTIVE briefed). Gone vs TMPIMAGE284 census scan: `phase-assets271` (3756), `phase-push305` (0), `phase-release247` (0), `phase-stockready54` (0). Changed among survivors: none noted (guard trio/ipa/muperfect exact; other survivors zero unchanged).
Phase dirs excl. own 30 -> 30 (0; +4 new (assets272, health263, status207, stocksess53) -4 gone (assets271, push305, release247, stockready54) = 0; scan snapshot 30, census end 30).
Depth≤2 nonzero total 7618896 -> 7619498 (+602; assets272 0 -> 2993 new, stocksess53 0 -> 1365 new, assets271 3756 -> gone, new nonzero +2 dir, gone nonzero -1 dir, net nonzero +1 (5 -> 6), net zero -1 (25 -> 24), guard/ipa/muperfect delta 0, net +602).
DU nonzero total 1366765920 -> 1366766522 (+602). All-phase du
total 1367088751 -> 1367089353 (+602). Zero count 25 -> 24
(depth≤2; gone zero push305/release247/stockready54 -3 zero, new zero health263/status207 +2 zero, new nonzero assets272/stocksess53 no zero effect, gone nonzero assets271 -1 nonzero no zero effect, net -1; see arithmetic above).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS272 audit PRESENT 22970 at probe (logs 4, scratch True at census snapshot); snapshot recorded, sibling may churn after. TMPIMAGE284 audit PRESENT (see prior census). Status207 PRESENT at probe (56705, logs 2, scratch True); release248 ABSENT at probe (logs 1, scratch False); hangsynth194 ABSENT at probe (logs 0, scratch False); health263 PRESENT at probe (18232, logs 17, scratch True); assets272 PRESENT at probe (22970, logs 4, scratch True); stocksess53 ABSENT at probe (logs 1, scratch True); push305 PRESENT at probe (4335, logs 8, scratch False). Endprobe churn 0 (30 -> 30).
Briefed-ACTIVE absent dirs at scan: tmp/phase-release248, tmp/phase-hangsynth194, tmp/phase-push305 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status207, tmp/phase-health263, tmp/phase-assets272, tmp/phase-stocksess53.
Guard trio fd10/drivers2/pack10 remaining then 7.964/9.469/7.968 at TMPIMAGE284 probe -> now 7.932/9.436/7.936 (recomputed live below).

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T12:30:43+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.243h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.312h) |
| tmp/phase-assets272 | 2993 | 2993 | 1 | 2026-12-12T12:29:39+02:00 | 2026-12-12T12:29:39+02:00 | ACTIVE briefed (<24h, 0.018h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.613h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.860h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.549h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 9.436h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 7.932h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.519h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.518h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.517h) |
| tmp/phase-health263 | 0 | 0 | 0 | 2026-12-12T12:29:12+02:00 | 2026-12-12T12:29:12+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.025h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.517h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 16.799h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.511h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.513h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 13.511h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 7.936h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.164h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.062h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.463h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.463h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.463h) |
| tmp/phase-status207 | 0 | 0 | 0 | 2026-12-12T12:28:45+02:00 | 2026-12-12T12:28:45+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.033h) |
| tmp/phase-stocksess53 | 1365 | 1365 | 1 | 2026-12-12T12:30:05+02:00 | 2026-12-12T12:30:05+02:00 | ACTIVE briefed (<24h, 0.010h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.462h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 16.675h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.062h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 15.163h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.472h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release248, tmp/phase-hangsynth194, tmp/phase-push305 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status207, tmp/phase-health263, tmp/phase-assets272, tmp/phase-stocksess53.
Endprobe churn: scan 30 -> census end 30 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS272 sibling audit PRESENT 22970 at probe (logs 4, scratch True at census snapshot); snapshot recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
4 of 7 briefed slots excl. own at snapshot scan; census end 30 excl. own).
Nonzero depth≤2 total 7619498 B; nonzero `du -sb` total
1366766522 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367089353 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (17.421h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (16.799h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(14.564h old); touch newest 2026-12-11T19:50:13+02:00 (16.675h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T12:30:43+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE284/TMPIMAGE283/TMPRECLAIM1, re-timed live
at probe 2026-12-12T12:30:43+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE284 tokens
(untouched vs TMPIMAGE284); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 7.932 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 9.436 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 7.936 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T12:30:43+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 7.932h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 9.436h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 7.936h remaining). Live depth≤2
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
status207/release248/hangsynth194/health263/assets272/stocksess53/push305/tmpimage285 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE284 hours 7.964/9.469/7.968 at its probe, TMPIMAGE283 hours 8.016/9.520/8.020 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage285.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7619498,
NONZERO_TOTAL_BYTES_DU 1366766522, ALL_PHASE_DU_TOTAL 1367089353,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 7.932/9.436/7.936,
prior 7.964/9.469/7.968,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status207
tmp/phase-release248 tmp/phase-hangsynth194
tmp/phase-health263 tmp/phase-assets272
tmp/phase-stocksess53 tmp/phase-push305
tmp/phase-tmpimage285
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets272
tmp/phase-health263 tmp/phase-status207 tmp/phase-stocksess53
tmp/phase-assets271 tmp/phase-push305 tmp/phase-release247 tmp/phase-stockready54
tmp/stockxbl/xbl.elf,
delta arithmetic 7619498-7618896=602,
1366766522-1366765920=602, 1367089353-1367088751=602,
30-30=0, 6-5=1, 24-25=-1,
6519803904, 6545985536,
-26181632, 0,
2993, 1365, 3756, 56705, 18232, 22970, 4335, 17.421, 16.799, 16.675, 14.564,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage285-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage285/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage285-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage285-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage285-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage285-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage285.py`,
`logs/phase-tmpimage285-*.log`.
