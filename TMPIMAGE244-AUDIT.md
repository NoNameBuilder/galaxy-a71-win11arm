# TMPIMAGE244 audit — `tmp/phase-*` census #244 (REPORT ONLY)
Lane TMPIMAGE244. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage244/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage244-*.log`.
Harness: `scripts/test-tmpimage244.py`.
Sources read: `TMPIMAGE243-AUDIT.md` (28 dirs excl. own scan, 5 nonzero
  7617943 B depth≤2 / 1366764967 B du, 23 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 10.327h /
  drivers2 11.831h / pack10 10.331h remaining then at
  2026-12-12T10:07:01+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS234-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 37470 at probe below, logs 10, scratch ABSENT).
Primary evidence: `logs/phase-tmpimage244-census.log` (probe
  2026-12-12T10:08:24+02:00, cutoff 2026-12-11T10:08:24+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
  logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status183 audit ABSENT logs 2 scratch True;
release207 audit 31183 logs 2 scratch True;
hangsynth168 audit ABSENT logs 1 scratch True;
health223 audit 20697 logs 18 scratch False;
assets234 audit 37470 logs 10 scratch False;
stocksess44 audit 14949 logs 2 scratch True;
push280 audit ABSENT logs 0 scratch True;
tmpimage244 audit ABSENT logs 1 scratch True;
tmpimage243 audit 20398 logs 6 scratch False;
ACTIVE_NAMES phase-status183 phase-release207 phase-hangsynth168 phase-health223 phase-assets234 phase-stocksess44 phase-push280 phase-tmpimage244.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 5 of 7 briefed slots excl. own (phase-status183, phase-release207, phase-hangsynth168, phase-stocksess44, phase-push280 present; phase-health223, phase-assets234 no dir at snapshot).
Own `phase-tmpimage244` excluded from counts.
Churn TMPIMAGE243 probe (2026-12-12T10:07:01+02:00) -> this probe scan (2026-12-12T10:08:24+02:00):
`phase-health223` dir gone vs TMPIMAGE243 census scan;
`phase-hangsynth168`, `phase-health224`, `phase-push280`, `phase-status183`, `phase-stocksess44` dirs new at census snapshot scan vs TMPIMAGE243 census scan;
`phase-assets234` dir seen pre-probe then absent at snapshot (volatile);
guard trio + ipa + muperfect unchanged;
ASSETS234 audit PRESENT 37470 at probe (logs 10, scratch ABSENT; snapshot only, may churn after probe).
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 32 -> 32 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 7331139584 at probe
(census log). TMPIMAGE243 probe token 7337414656.
Arithmetic: 7331139584-7337414656=-6275072
Arithmetic: 7331086336-7337394176=-6307840
Arithmetic: 7331086336-7337414656=-6328320
Arithmetic: 7626888-7617943=8945
Arithmetic: 1366773912-1366764967=8945
Arithmetic: 1367096743-1367087798=8945
Arithmetic: 32-28=4
Arithmetic: 6-5=1
Arithmetic: 26-23=3
Arithmetic: 3778+7970-2803=8945
Arithmetic: 11997+1668659+3778+117808+5816676+7970=7626888
Arithmetic: 430722241+929689528+3778+117808+6232587+7970=1366773912
Arithmetic: 1366773912+322831=1367096743
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE243 probe by -6275072 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7331139584 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 32
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 26
- NONZERO_TOTAL_BYTES_DEPTH2 7626888
- NONZERO_TOTAL_BYTES_DU 1366773912
- ALL_PHASE_DU_TOTAL 1367096743
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7331139584
- DF_FREE_END 7331086336

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-243 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (26; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage244` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status183/release207/hangsynth168/health223/assets234/stocksess44/push280 + own — tmp/phase-status183 tmp/phase-release207 tmp/phase-hangsynth168 tmp/phase-health223 tmp/phase-assets234 tmp/phase-stocksess44 tmp/phase-push280 tmp/phase-tmpimage244 — 5 of 7 briefed present at snapshot scan: status183, release207, hangsynth168, stocksess44, push280);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-health224).

## Delta vs TMPIMAGE243

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE243:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE243 census scan: `phase-health223`.
New at census snapshot scan: `phase-hangsynth168`, `phase-health224`, `phase-push280`, `phase-status183`, `phase-stocksess44`.
Intermediate volatile: `phase-assets234` present pre-probe, absent at snapshot.
Phase dirs excl. own 28 -> 32 (+4; +5 new (hangsynth168, health224, push280, status183, stocksess44) -1 gone (health223) = +4; scan snapshot 32, census end 32).
Depth≤2 nonzero total 7617943 -> 7626888 (+8945; new nonzero +11748 (hangsynth168 3778 + status183 7970),
gone nonzero -2803 (health223 2803),
new zero +3 dirs (health224, push280, stocksess44),
gone zero 0 dirs,
guard/ipa/muperfect delta 0,
net +8945).
Arithmetic: 7626888-7617943=8945
Arithmetic: 1366773912-1366764967=8945
Arithmetic: 1367096743-1367087798=8945
Arithmetic: 32-28=4
Arithmetic: 6-5=1
Arithmetic: 26-23=3
DU nonzero total 1366764967 -> 1366773912 (+8945). All-phase du
total 1367087798 -> 1367096743 (+8945). Zero count 23 -> 26
(depth≤2; gone nonzero health223, new nonzero hangsynth168/status183, new zero health224/push280/stocksess44).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS234 audit PRESENT 37470 at probe, logs 10, scratch ABSENT at census snapshot; snapshot-or-absent recorded, sibling may churn after. TMPIMAGE243 audit PRESENT at probe (20398 B, logs 6, scratch ABSENT). Status183 audit ABSENT at probe; release207 PRESENT 31183, health223 PRESENT 20697, stocksess44 PRESENT 14949 at probe; hangsynth168 ABSENT at probe; push280 ABSENT at probe; assets234 PRESENT at probe. Endprobe churn 0 (32 -> 32).
Briefed-ACTIVE absent dirs at scan: tmp/phase-health223, tmp/phase-assets234 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status183, tmp/phase-release207, tmp/phase-hangsynth168, tmp/phase-stocksess44, tmp/phase-push280.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T10:08:24+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.871h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 2.940h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.241h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.488h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.177h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 11.808h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 10.304h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.147h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.146h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.145h) |
| tmp/phase-hangsynth168 | 3778 | 3778 | 1 | 2026-12-12T10:07:58+02:00 | 2026-12-12T10:07:58+02:00 | ACTIVE briefed nonzero (<24h, 0.007h) |
| tmp/phase-health224 | 0 | 0 | 0 | 2026-12-12T10:08:09+02:00 | 2026-12-12T10:08:09+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.004h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.145h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 14.427h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.139h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.141h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 11.139h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 10.307h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.792h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.690h) |
| tmp/phase-push280 | 0 | 0 | 0 | 2026-12-12T10:07:11+02:00 | 2026-12-12T10:07:11+02:00 | ZERO (ACTIVE briefed zero <24h, 0.020h) |
| tmp/phase-release207 | 0 | 0 | 0 | 2026-12-12T10:06:57+02:00 | 2026-12-12T10:06:57+02:00 | ZERO (ACTIVE briefed zero <24h, 0.024h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.091h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.091h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.091h) |
| tmp/phase-status183 | 7970 | 7970 | 1 | 2026-12-12T10:07:56+02:00 | 2026-12-12T10:07:56+02:00 | ACTIVE briefed nonzero (<24h, 0.008h) |
| tmp/phase-stocksess44 | 0 | 0 | 0 | 2026-12-12T10:07:38+02:00 | 2026-12-12T10:07:38+02:00 | ZERO (ACTIVE briefed zero <24h, 0.013h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.090h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.303h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.690h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.791h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.100h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-health223, tmp/phase-assets234 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status183, tmp/phase-release207, tmp/phase-hangsynth168, tmp/phase-stocksess44, tmp/phase-push280.
Endprobe churn: scan 32 -> census end 32 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS234 sibling audit PRESENT 37470 at probe (logs 10, scratch ABSENT at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 32 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 26 depth≤2; briefed-ACTIVE dirs present
 5 of 7 briefed slots excl. own at snapshot scan; census end 32 excl. own).
Nonzero depth≤2 total 7626888 B; nonzero `du -sb` total
1366773912 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367096743 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (15.049h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (14.427h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(12.192h old); touch newest 2026-12-11T19:50:13+02:00 (14.303h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T10:08:24+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE243/TMPIMAGE242/TMPRECLAIM1, re-timed live
at probe 2026-12-12T10:08:24+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE243 tokens
(untouched vs TMPIMAGE243); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 10.304 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 11.808 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 10.307 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T10:08:24+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 10.304h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 11.808h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 10.307h remaining). Live depth≤2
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
status183/release207/hangsynth168/health223/assets234/stocksess44/push280/tmpimage244 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE243 hours 10.327/11.831/10.331 at its probe, TMPIMAGE242 hours 10.363/11.867/10.367 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage244.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 32, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 26 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7626888,
NONZERO_TOTAL_BYTES_DU 1366773912, ALL_PHASE_DU_TOTAL 1367096743,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 10.304/11.808/10.307,
prior 10.327/11.831/10.331,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status183
tmp/phase-release207 tmp/phase-hangsynth168
tmp/phase-health223 tmp/phase-assets234
tmp/phase-stocksess44 tmp/phase-push280
tmp/phase-tmpimage244
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-health224
tmp/phase-health223 tmp/phase-assets234
tmp/stockxbl/xbl.elf,
delta arithmetic 7626888-7617943=8945,
1366773912-1366764967=8945, 1367096743-1367087798=8945,
32-28=4, 6-5=1, 26-23=3,
7331139584, 7337414656, 7331086336, 7337394176,
-6275072, -6307840, -6328320, 8945, 3778, 7970, 2803, 20398, 31183, 20697, 14949, 37470, 15.049, 14.427, 14.303, 12.192,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage244-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage244/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage244-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage244-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage244-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage244-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage244.py`,
`logs/phase-tmpimage244-*.log`.
