# TMPIMAGE245 audit — `tmp/phase-*` census #245 (REPORT ONLY)
Lane TMPIMAGE245. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage245/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage245-*.log`.
Harness: `scripts/test-tmpimage245.py`.
Sources read: `TMPIMAGE244-AUDIT.md` (32 dirs excl. own scan, 6 nonzero
  7626888 B depth≤2 / 1366773912 B du, 26 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 10.304h /
  drivers2 11.808h / pack10 10.307h remaining then at
  2026-12-12T10:08:24+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS235-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 39498 at probe below, logs 6, scratch True).
Primary evidence: `logs/phase-tmpimage245-census.log` (probe
  2026-12-12T10:09:57+02:00, cutoff 2026-12-11T10:09:57+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
  logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status183 audit 64232 logs 2 scratch True;
release208 audit ABSENT logs 1 scratch True;
hangsynth168 audit ABSENT logs 5 scratch False;
health224 audit 20508 logs 19 scratch False;
assets235 audit 39498 logs 6 scratch True;
pitgate40 audit 9719 logs 6 scratch False;
push280 audit 4394 logs 8 scratch False;
tmpimage245 audit ABSENT logs 1 scratch True;
tmpimage244 audit 20849 logs 6 scratch False;
ACTIVE_NAMES phase-status183 phase-release208 phase-hangsynth168 phase-health224 phase-assets235 phase-pitgate40 phase-push280 phase-tmpimage245.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 3 of 7 briefed slots excl. own (phase-status183, phase-release208, phase-assets235 present; phase-hangsynth168, phase-health224, phase-pitgate40, phase-push280 no dir at snapshot).
Own `phase-tmpimage245` excluded from counts.
Churn TMPIMAGE244 probe (2026-12-12T10:08:24+02:00) -> this probe scan (2026-12-12T10:09:57+02:00):
`phase-hangsynth168`, `phase-health224`, `phase-push280`, `phase-release207`, `phase-stocksess44` dirs gone vs TMPIMAGE244 census scan;
`phase-assets235`, `phase-release208` dirs new at census snapshot scan vs TMPIMAGE244 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS235 audit PRESENT 39498 at probe (logs 6, scratch True; snapshot only, may churn after probe).
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 29 -> 29 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 7326175232 at probe
(census log). TMPIMAGE244 probe token 7331139584.
Arithmetic: 7326175232-7331139584=-4964352
Arithmetic: 7326113792-7331086336=-4972544
Arithmetic: 7326113792-7331139584=-5025792
Arithmetic: 7326113792-7326175232=-61440
Arithmetic: 7705051-7626888=78163
Arithmetic: 1366852075-1366773912=78163
Arithmetic: 1367174906-1367096743=78163
Arithmetic: 29-32=-3
Arithmetic: 7-6=1
Arithmetic: 22-26=-4
Arithmetic: 50754+31187-3778=78163
Arithmetic: 11997+1668659+50754+117808+5816676+31187+7970=7705051
Arithmetic: 430722241+929689528+50754+117808+6232587+31187+7970=1366852075
Arithmetic: 1366852075+322831=1367174906
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE244 probe by -4964352 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7326175232 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 7
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7705051
- NONZERO_TOTAL_BYTES_DU 1366852075
- ALL_PHASE_DU_TOTAL 1367174906
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7326175232
- DF_FREE_END 7326113792

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-244 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage245` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status183/release208/hangsynth168/health224/assets235/pitgate40/push280 + own — tmp/phase-status183 tmp/phase-release208 tmp/phase-hangsynth168 tmp/phase-health224 tmp/phase-assets235 tmp/phase-pitgate40 tmp/phase-push280 tmp/phase-tmpimage245 — 3 of 7 briefed present at snapshot scan: status183, release208, assets235);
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

## Delta vs TMPIMAGE244

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE244:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE244 census scan: `phase-hangsynth168`, `phase-health224`, `phase-push280`, `phase-release207`, `phase-stocksess44`.
New at census snapshot scan: `phase-assets235`, `phase-release208`.
Phase dirs excl. own 32 -> 29 (-3; +2 new (assets235, release208) -5 gone (hangsynth168, health224, push280, release207, stocksess44) = -3; scan snapshot 29, census end 29).
Depth≤2 nonzero total 7626888 -> 7705051 (+78163; new nonzero +81941 (assets235 50754 + release208 31187),
gone nonzero -3778 (hangsynth168 3778),
new zero 0 dirs,
gone zero -4 dirs (health224, push280, release207, stocksess44),
guard/ipa/muperfect delta 0,
net +78163).
Arithmetic: 7705051-7626888=78163
Arithmetic: 1366852075-1366773912=78163
Arithmetic: 1367174906-1367096743=78163
Arithmetic: 29-32=-3
Arithmetic: 7-6=1
Arithmetic: 22-26=-4
DU nonzero total 1366773912 -> 1366852075 (+78163). All-phase du
total 1367096743 -> 1367174906 (+78163). Zero count 26 -> 22
(depth≤2; gone nonzero hangsynth168, new nonzero assets235/release208, gone zero health224/push280/release207/stocksess44).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS235 audit PRESENT 39498 at probe, logs 6, scratch True at census snapshot; snapshot-or-absent recorded, sibling may churn after. TMPIMAGE244 audit PRESENT at probe (20849 B, logs 6, scratch False). Status183 audit PRESENT 64232 at probe; release208 ABSENT at probe; health224 PRESENT 20508, pitgate40 PRESENT 9719 at probe; hangsynth168 ABSENT at probe; push280 PRESENT 4394 at probe; assets235 PRESENT at probe. Endprobe churn 0 (29 -> 29).
Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth168, tmp/phase-health224, tmp/phase-pitgate40, tmp/phase-push280 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status183, tmp/phase-release208, tmp/phase-assets235.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T10:09:57+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.897h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 2.966h) |
| tmp/phase-assets235 | 50754 | 50754 | 4 | 2026-12-12T10:09:56+02:00 | 2026-12-12T10:09:56+02:00 | ACTIVE briefed nonzero (<24h, 0.000h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.267h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.514h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.203h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 11.782h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 10.278h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.173h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.172h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.171h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.171h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 14.453h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.166h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.167h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 11.165h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 10.282h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.818h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.716h) |
| tmp/phase-release208 | 31187 | 31187 | 1 | 2026-12-12T10:09:58+02:00 | 2026-12-12T10:09:58+02:00 | ACTIVE briefed nonzero (<24h, 0.000h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.117h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.117h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.117h) |
| tmp/phase-status183 | 7970 | 7970 | 1 | 2026-12-12T10:07:56+02:00 | 2026-12-12T10:07:56+02:00 | ACTIVE briefed nonzero (<24h, 0.034h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.116h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.329h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.716h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.817h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.126h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth168, tmp/phase-health224, tmp/phase-pitgate40, tmp/phase-push280 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status183, tmp/phase-release208, tmp/phase-assets235.
Endprobe churn: scan 29 -> census end 29 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS235 sibling audit PRESENT 39498 at probe (logs 6, scratch True at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 depth≤2; briefed-ACTIVE dirs present
 3 of 7 briefed slots excl. own at snapshot scan; census end 29 excl. own).
Nonzero depth≤2 total 7705051 B; nonzero `du -sb` total
1366852075 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367174906 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (15.075h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (14.453h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(12.218h old); touch newest 2026-12-11T19:50:13+02:00 (14.329h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T10:09:57+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE244/TMPIMAGE243/TMPRECLAIM1, re-timed live
at probe 2026-12-12T10:09:57+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE244 tokens
(untouched vs TMPIMAGE244); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 10.278 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 11.782 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 10.282 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T10:09:57+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 10.278h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 11.782h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 10.282h remaining). Live depth≤2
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
status183/release208/hangsynth168/health224/assets235/pitgate40/push280/tmpimage245 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE244 hours 10.304/11.808/10.307 at its probe, TMPIMAGE243 hours 10.327/11.831/10.331 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage245.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 7,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7705051,
NONZERO_TOTAL_BYTES_DU 1366852075, ALL_PHASE_DU_TOTAL 1367174906,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 10.278/11.782/10.282,
prior 10.304/11.808/10.307,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status183
tmp/phase-release208 tmp/phase-hangsynth168
tmp/phase-health224 tmp/phase-assets235
tmp/phase-pitgate40 tmp/phase-push280
tmp/phase-tmpimage245
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7705051-7626888=78163,
1366852075-1366773912=78163, 1367174906-1367096743=78163,
29-32=-3, 7-6=1, 22-26=-4,
7326175232, 7331139584, 7326113792, 7331086336,
-4964352, -4972544, -5025792, -61440, 78163, 50754, 31187, 3778, 7970, 20849, 64232, 20508, 39498, 9719, 4394, 37470, 15.075, 14.453, 14.329, 12.218,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage245-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage245/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage245-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage245-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage245-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage245-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage245.py`,
`logs/phase-tmpimage245-*.log`.
