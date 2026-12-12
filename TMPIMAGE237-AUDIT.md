# TMPIMAGE237 audit — `tmp/phase-*` census #237 (REPORT ONLY)
Lane TMPIMAGE237. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage237/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage237-*.log`.
Harness: `scripts/test-tmpimage237.py`.
Sources read: `TMPIMAGE236-AUDIT.md` (31 dirs excl. own scan, 5 nonzero
  7623641 B depth≤2 / 1366770665 B du, 26 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 10.619h /
  drivers2 12.123h / pack10 10.623h remaining then at
  2026-12-12T09:49:27+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS224-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 32205 B at probe below, logs 10, scratch ABSENT).
Primary evidence: `logs/phase-tmpimage237-census.log` (probe
 2026-12-12T09:51:06+02:00, cutoff 2026-12-11T09:51:06+02:00;
 end listdir re-check in same log at 2026-12-12T09:51:06+02:00,
 names/mtimes only, no sizes).
Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status179 audit 52267 logs 2 scratch PRESENT;
release200 audit 29675 logs 5 scratch ABSENT;
hangsynth162 audit ABSENT logs 1 scratch PRESENT;
health215 audit 19866 logs 19 scratch ABSENT;
assets224 audit 32205 logs 10 scratch ABSENT;
photorec39 audit 13722 logs 0 scratch ABSENT;
push274 audit 4253 logs 7 scratch ABSENT;
tmpimage237 audit ABSENT logs 1 scratch PRESENT;
tmpimage236 audit 21056 logs 7 scratch ABSENT.
ACTIVE_NAMES phase-status179 phase-release200 phase-hangsynth162 phase-health215 phase-assets224 phase-photorec39 phase-push274 phase-tmpimage237.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 2 of 7 briefed slots excl. own (phase-status179, phase-hangsynth162 present; phase-release200, phase-health215, phase-assets224, phase-photorec39, phase-push274 no dir at snapshot).
Own `phase-tmpimage237` excluded from counts.
Churn TMPIMAGE236 probe (2026-12-12T09:49:27+02:00) -> this probe scan (2026-12-12T09:51:06+02:00):
`phase-devsess41`, `phase-health215`, `phase-push274`, `phase-release200` dirs gone vs TMPIMAGE236 census scan;
`phase-assets225`, `phase-health216`, `phase-push275`, `phase-status179` dirs new at census snapshot scan vs TMPIMAGE236 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS224 audit PRESENT 32205 at probe (logs 10, scratch ABSENT; was PRESENT at TMPIMAGE236 probe as ASSETS223 33164); snapshot-or-absent, may churn after probe — snapshot only.
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T09:51:06+02:00 -> 2026-12-12T09:51:06+02:00: dir list 31 -> 31 excl. own (listdir only, no sizes; no change in census log).
Endprobe siblings at census endprobe: dir list 31; sibling audits status179 52267, release200 29675, hangsynth162 ABSENT, health215 19866, assets224 32205, photorec39 13722, push274 4253, tmpimage236 21056 on recheck.
Disk watch: census-live DF_FREE_LIVE 7384014848 at probe
(census log). TMPIMAGE236 probe token 7395586048.
Arithmetic: 7384014848-7395586048=-11571200
Arithmetic: 7384014848-7395405824=-11390976
Arithmetic: 7679578-7623641=55937
Arithmetic: 1366826602-1366770665=55937
Arithmetic: 1367149433-1367093496=55937
Arithmetic: 31-31=0
Arithmetic: 8-5=3
Arithmetic: 23-26=-3
Arithmetic: 2897+1849+716+58976-8501=55937
Arithmetic: 58976-8501=50475
Arithmetic: 50475+2897=53372
Arithmetic: 53372+1849=55221
Arithmetic: 55221+716=55937
Arithmetic: 11997+1668659+2897+1849+716+58976+117808+5816676=7679578
Arithmetic: 430722241+929689528+2897+1849+716+58976+117808+6232587=1366826602
Arithmetic: 1366826602+322831=1367149433
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE236 probe by -11571200 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7384014848 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 31
- NONZERO_PHASE_DIRS_LIVE 8
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7679578
- NONZERO_TOTAL_BYTES_DU 1366826602
- ALL_PHASE_DU_TOTAL 1367149433
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7384014848
- DF_FREE_END 7384014848

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-236 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage237` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status179/release200/hangsynth162/health215/assets224/photorec39/push274 + own — tmp/phase-status179 tmp/phase-release200 tmp/phase-hangsynth162 tmp/phase-health215 tmp/phase-assets224 tmp/phase-photorec39 tmp/phase-push274 tmp/phase-tmpimage237 — 2 of 7 briefed present at snapshot scan: status179, hangsynth162);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, phase-assets225, phase-health216, phase-push275).

## Delta vs TMPIMAGE236

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE236:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE236 census scan: `phase-devsess41`, `phase-health215`, `phase-push274`, `phase-release200`.
New at census snapshot scan: `phase-assets225`, `phase-health216`, `phase-push275`, `phase-status179`.
Phase dirs excl. own 31 -> 31 (+0; +4 new (assets225, health216, push275, status179) -4 gone (devsess41, health215, push274, release200) = +0; scan snapshot 31, census end 31).
Depth≤2 nonzero total 7623641 -> 7679578 (+55937; new nonzero +2897 (assets225) +1849 (health216) +716 (push275),
hangsynth162 growth +58976 (0 -> 58976),
gone nonzero -8501 (health215),
gone zero -3 dirs (devsess41, push274, release200),
new zero +1 dir (status179),
guard/ipa/muperfect delta 0,
net +55937).
Arithmetic: 7679578-7623641=55937
Arithmetic: 1366826602-1366770665=55937
Arithmetic: 1367149433-1367093496=55937
Arithmetic: 31-31=0
Arithmetic: 8-5=3
Arithmetic: 23-26=-3
DU nonzero total 1366770665 -> 1366826602 (+55937). All-phase du
total 1367093496 -> 1367149433 (+55937). Zero count 26 -> 23
(depth≤2; gone zero devsess41/push274/release200, new zero status179, new nonzero assets225/health216/push275, gone nonzero health215, hangsynth162 zero->nonzero).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS224 audit PRESENT 32205 at probe, logs 10, scratch ABSENT at census snapshot; snapshot-or-absent recorded, sibling may churn after (endprobe logs 10, scratch ABSENT). TMPIMAGE236 audit PRESENT at probe (21056 B, logs 7, scratch ABSENT). Photorec39 audit PRESENT 13722, assets224 PRESENT 32205 at probe; hangsynth162 ABSENT at probe; status179 PRESENT 52267, release200 PRESENT 29675, health215 PRESENT 19866, push274 PRESENT 4253 at probe. No endprobe-added dirs in scan snapshot (31); census end 31.
Briefed-ACTIVE absent dirs at scan: tmp/phase-release200, tmp/phase-health215, tmp/phase-assets224, tmp/phase-photorec39, tmp/phase-push274 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status179, tmp/phase-hangsynth162.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T09:51:06+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.583h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 2.651h) |
| tmp/phase-assets225 | 2897 | 2897 | 1 | 2026-12-12T09:50:56+02:00 | 2026-12-12T09:50:56+02:00 | ACTIVE-UNKNOWN nonzero (<24h, 0.003h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.952h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.200h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.888h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 12.096h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 10.592h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.858h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.858h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.857h) |
| tmp/phase-hangsynth162 | 58976 | 58976 | 1 | 2026-12-12T09:50:19+02:00 | 2026-12-12T09:50:42+02:00 | ACTIVE briefed nonzero (<24h, 0.007h) |
| tmp/phase-health216 | 1849 | 1849 | 2 | 2026-12-12T09:50:57+02:00 | 2026-12-12T09:50:59+02:00 | ACTIVE-UNKNOWN nonzero (<24h, 0.002h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.857h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 14.139h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.851h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.852h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 10.851h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 10.596h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.504h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.402h) |
| tmp/phase-push275 | 716 | 716 | 1 | 2026-12-12T09:50:58+02:00 | 2026-12-12T09:50:59+02:00 | ACTIVE-UNKNOWN nonzero (<24h, 0.002h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.803h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.803h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.802h) |
| tmp/phase-status179 | 0 | 0 | 0 | 2026-12-12T09:49:38+02:00 | 2026-12-12T09:49:38+02:00 | ZERO (ACTIVE briefed <24h, 0.024h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.802h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.015h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.402h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.502h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.812h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release200, tmp/phase-health215, tmp/phase-assets224, tmp/phase-photorec39, tmp/phase-push274 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-status179, tmp/phase-hangsynth162.
Endprobe churn: scan 31 -> census end 31 (no change at 09:51:06).
ASSETS224 sibling audit PRESENT 32205 at probe (logs 10, scratch ABSENT at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 31 (NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
 2 of 7 briefed slots excl. own at snapshot scan; census end 31 excl. own).
Nonzero depth≤2 total 7679578 B; nonzero `du -sb` total
1366826602 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367149433 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (14.761h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (14.139h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(11.904h old); touch newest 2026-12-11T19:50:13+02:00 (14.015h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T09:51:06+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE236/TMPIMAGE235/TMPRECLAIM1, re-timed live
at probe 2026-12-12T09:51:06+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE236 tokens
(untouched vs TMPIMAGE236); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 10.592 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 12.096 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 10.596 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T09:51:06+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 10.592h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 12.096h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 10.596h remaining). Live depth≤2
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
status179/release200/hangsynth162/health215/assets224/photorec39/push274/tmpimage237 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE236 hours 10.619/12.123/10.623 at its probe, TMPIMAGE235 hours 10.649/12.153/10.653 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage237.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 31, NONZERO_PHASE_DIRS_LIVE 8,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7679578,
NONZERO_TOTAL_BYTES_DU 1366826602, ALL_PHASE_DU_TOTAL 1367149433,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 10.592/12.096/10.596,
prior 10.619/12.123/10.623,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status179
tmp/phase-release200 tmp/phase-hangsynth162
tmp/phase-health215 tmp/phase-assets224
tmp/phase-photorec39 tmp/phase-push274
tmp/phase-tmpimage237
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets225
tmp/phase-health216 tmp/phase-push275
tmp/stockxbl/xbl.elf,
delta arithmetic 7679578-7623641=55937,
1366826602-1366770665=55937, 1367149433-1367093496=55937,
31-31=0, 8-5=3, 23-26=-3,
7384014848, 7395586048, 7395405824,
-11571200, 55937, 21056, 32205, 52267, 29675, 19866, 13722, 4253, 14.761, 14.139, 14.015, 11.904,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage237-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage237/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage237-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage237-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage237-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage237-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage237.py`,
`logs/phase-tmpimage237-*.log`.
