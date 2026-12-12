# TMPIMAGE112 audit — `tmp/phase-*` census #112 (REPORT ONLY)

Lane TMPIMAGE112. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage112/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage112-*.log`.
Harness: `scripts/test-tmpimage112.py`.

Sources read: `TMPIMAGE111-AUDIT.md` (26 dirs excl. own, 4 nonzero
7615140 B depth≤2 / 1366762164 B du at its snapshot, 22 zero,
stale 0, stockxbl keeper 4194304 B; HOLD trio fd10 14.818h /
drivers2 16.323h / pack10 14.822h remaining then, crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS110-AUDIT.md` sibling
snapshot-or-absent (PRESENT at census probe below, 21894 B,
logs 3, scratch PRESENT).
Primary evidence: `logs/phase-tmpimage112-census.log` (probe
2026-12-12T05:38:32+02:00, cutoff 2026-12-11T05:38:32+02:00;
end listdir re-check in same log 2026-12-12T05:38:33+02:00,
names/mtimes only, no sizes).
Sibling fix probe: `logs/phase-tmpimage112-siblingfix.log`
(stocksess17 naming correction, status95 churn after census
probe start).

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status95 audit ABSENT logs 1 scratch ABSENT (audit PRESENT 44567 B by siblingfix probe after census, churn);
release92 audit PRESENT 27897 logs 1 scratch PRESENT;
hangsynth86 audit ABSENT logs 0 scratch PRESENT;
health121 audit PRESENT 16072 logs 15 scratch PRESENT;
assets110 audit PRESENT 21894 logs 3 scratch PRESENT;
stocksess17 audit PRESENT 12782 logs 5 scratch ABSENT (siblingfix probe; census script probed stockready17 ABSENT logs 0 scratch ABSENT, corrected);
push187 audit PRESENT 4179 logs 3 scratch ABSENT;
tmpimage112 audit ABSENT logs 1 scratch PRESENT;
status94 audit PRESENT 43510 logs 5 scratch ABSENT;
release91 audit PRESENT 27941 logs 5 scratch ABSENT;
hangsynth85 audit ABSENT logs 6 scratch ABSENT;
health120 audit PRESENT 15443 logs 19 scratch ABSENT;
assets109 audit PRESENT 20802 logs 8 scratch ABSENT;
stockready16 audit PRESENT 8768 logs 5 scratch ABSENT;
tmpimage111 audit PRESENT 19058 logs 6 scratch ABSENT.
ACTIVE_NAMES phase-status95 phase-release92 phase-hangsynth86 phase-health121 phase-assets110 phase-stocksess17 phase-push187 phase-tmpimage112.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed excl. own (status95 no dir at snapshot;
release92 present 0 B;
hangsynth86 present 40308 B;
health121 present 0 B;
assets110 present 3731 B;
stocksess17 no dir at snapshot;
push187 no dir at snapshot).
Own `phase-tmpimage112` excluded from counts.
Churn TMPIMAGE111 probe (05:37:30) -> this probe scan (05:38:32):
`phase-assets110` 3731 B, `phase-hangsynth86` 40308 B,
`phase-release92` 0 B dirs new vs TMPIMAGE111 census;
guard trio + ipa + muperfect unchanged;
ASSETS110 audit PRESENT at probe (21894 B, logs 3, scratch PRESENT; sibling snapshot-or-absent).
Churn volatile during census minutes — snapshot only.
Endprobe churn 05:38:32 -> 05:38:33: none by name;
29 dirs excl. own at census snapshot -> 29 at endprobe
(listdir only, -0 +0).

Disk watch: census-live DF_FREE_LIVE 8157925376 at probe
(census log). TMPIMAGE111 probe token 8160088064, TMPIMAGE110 probe token 8168878080, TMPIMAGE109 probe token 8172888064, TMPIMAGE108 probe token 8177037312, TMPIMAGE107 probe token 8185745408, TMPIMAGE106 probe token 8195440640 carried here in arithmetic.
Arithmetic: 8157925376-8160088064=-2162688
Arithmetic: 8157925376-8168878080=-10952704
Arithmetic: 8157925376-8172888064=-14962688
Arithmetic: 8157925376-8177037312=-19111936
Arithmetic: 8157925376-8185745408=-27820032
Arithmetic: 8157925376-8195440640=-37515264
Live free below TMPIMAGE111 probe by 2162688 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
8157925376 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7659179
- NONZERO_TOTAL_BYTES_DU 1366806203
- ALL_PHASE_DU_TOTAL 1367129034
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 8157925376

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-111 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2). `phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage112` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status95/release92/hangsynth86/health121/assets110/stocksess17/push187 + own — present as dir at snapshot: 4 of 7);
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
not briefed ACTIVE this lane; phase-health121 now briefed ACTIVE this lane).

## Delta vs TMPIMAGE111

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE111:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE111 census snapshot: none by name in snapshot scan.
New at census snapshot: `phase-assets110` 3731, `phase-hangsynth86` 40308, `phase-release92` 0.
Phase dirs excl. own 26 -> 29 (+3; +3 new +0 gone = +3).
Depth≤2 nonzero total 7615140 -> 7659179 (+44039; new +44039,
gone -0,
net +44039).
Arithmetic: 3731+40308=44039
Arithmetic: 0+44039=44039
Arithmetic: 44039-0=44039
Arithmetic: 7659179-7615140=44039
Arithmetic: 1366806203-1366762164=44039
Arithmetic: 1367129034-1367084995=44039
Arithmetic: 29-26=3
Arithmetic: 6-4=2
Arithmetic: 23-22=1
Arithmetic: 11997+1668659+117808+5816676=7615140
Arithmetic: 430722241+929689528+117808+6232587=1366762164
Arithmetic: 1366762164+322831=1367084995
Arithmetic: 3731+11997+1668659+40308+117808+5816676=7659179
Arithmetic: 3731+430722241+929689528+40308+117808+6232587=1366806203
Arithmetic: 1366806203+322831=1367129034
DU nonzero total 1366762164 -> 1366806203 (+44039). All-phase du
total 1367084995 -> 1367129034 (+44039). Zero count 22 -> 23
(depth≤2; new zero release92, other zero unchanged, new nonzero assets110/hangsynth86).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 05:38:32. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-assets110 | 3731 | 3731 | 1 | 2026-12-12T05:37:52+02:00 | 2026-12-12T05:37:52+02:00 | ACTIVE (briefed) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 16.306h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 14.801h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hangsynth86 | 40308 | 40308 | 1 | 2026-12-12T05:38:10+02:00 | 2026-12-12T05:38:10+02:00 | ACTIVE (briefed) |
| tmp/phase-health121 | 0 | 0 | 0 | 2026-12-12T05:37:14+02:00 | 2026-12-12T05:37:14+02:00 | ACTIVE ZERO (briefed) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 9.929h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 14.805h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-release92 | 0 | 0 | 0 | 2026-12-12T05:37:52+02:00 | 2026-12-12T05:37:52+02:00 | ACTIVE ZERO (briefed) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |

Briefed-ACTIVE absent dirs: tmp/phase-status95, tmp/phase-stocksess17, tmp/phase-push187 no dir at snapshot scan.
Endprobe churn: none by name after census snapshot (listdir only).
ASSETS110 sibling audit PRESENT at probe (21894 B, logs 3, scratch PRESENT); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
4 of 7 excl. own at snapshot scan).
Nonzero depth≤2 total 7659179 B; nonzero `du -sb` total
1366806203 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367129034 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (10.552h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (9.929h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(7.695h old); touch newest 2026-12-11T19:50:13+02:00 (9.805h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T05:38:32+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE111/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 05:38:32 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE111 tokens
(untouched vs TMPIMAGE111); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 14.801 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 16.306 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 14.805 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T05:38:32+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 14.801h), before
2026-12-12T21:56:52+02:00 (drivers2, 16.306h), and before
2026-12-12T20:26:51+02:00 (pack10, 14.805h). Live depth≤2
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
status95/release92/hangsynth86/health121/assets110/stocksess17/push187/tmpimage112/status94 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE111 hours 14.818/16.323/14.822 at
its probe, TMPIMAGE110 hours 14.843/16.347/14.847 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage112.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7659179,
NONZERO_TOTAL_BYTES_DU 1366806203, ALL_PHASE_DU_TOTAL 1367129034,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 14.801/16.306/14.805,
prior 14.818/16.323/14.822,
prior 14.843/16.347/14.847,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status95
tmp/phase-release92 tmp/phase-hangsynth86
tmp/phase-health121 tmp/phase-assets110
tmp/phase-stocksess17 tmp/phase-push187
tmp/phase-tmpimage112 tmp/phase-tmpimage111
tmp/phase-status94 tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets109 tmp/phase-hangsynth85 tmp/phase-status93
tmp/stockxbl/xbl.elf,
delta arithmetic 7659179-7615140=44039,
1366806203-1366762164=44039, 1367129034-1367084995=44039,
29-26=3, 6-4=2, 23-22=1,
3731+40308=44039, 0+44039=44039, 44039-0=44039,
8157925376, 8160088064, 8168878080, 8172888064, 8177037312, 8185745408, 8195440640,
43510, 27941, 27897, 16072, 21894, 12782, 4179, 15443, 20802, 8768, 19058, 44567, 3731, 40308, 44039, -2162688, 9.929, 9.805, 7.695, 10.552,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage112-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage112/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage112-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage112-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage112-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage112-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage112.py`,
`logs/phase-tmpimage112-*.log`.
