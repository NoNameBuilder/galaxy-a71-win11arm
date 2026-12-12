# TMPIMAGE167 audit — `tmp/phase-*` census #167 (REPORT ONLY)

Lane TMPIMAGE167. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage167/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage167-*.log`.
Harness: `scripts/test-tmpimage167.py`.

Sources read: `TMPIMAGE166-AUDIT.md` (32 dirs excl. own, 8 nonzero
7817689 B depth≤2 / 1366964713 B du, 24 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 13.182h /
drivers2 14.686h / pack10 13.186h remaining then at
2026-12-12T07:15:41+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS160-AUDIT.md` sibling
snapshot-or-absent (PRESENT 42732 B at probe and at endprobe
this lane, logs 9, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage167-census.log` (probe
2026-12-12T07:17:26+02:00, cutoff 2026-12-11T07:17:26+02:00;
end listdir re-check in same log 2026-12-12T07:17:26+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status133 audit ABSENT logs 0 scratch ABSENT;
release139 audit PRESENT 27097 logs 5 scratch ABSENT;
hangsynth121 audit PRESENT acpi/HANGSYNTH121-AUDIT.md 83220 logs 1 scratch PRESENT
(root `HANGSYNTH121-AUDIT.md` ABSENT);
shafix79 audit ABSENT logs 4 scratch PRESENT;
assets160 audit PRESENT 42732 logs 9 scratch ABSENT;
photorec26 audit PRESENT 12268 logs 0 scratch ABSENT;
push223 audit ABSENT logs 0 scratch PRESENT;
tmpimage167 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status133 phase-release139 phase-hangsynth121 phase-shafix79 phase-assets160 phase-photorec26 phase-push223 phase-tmpimage167.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (hangsynth121 present 30889 B, push223 present 0 B, shafix79 present 0 B; status133/release139/assets160/photorec26 no dir at snapshot).
Own `phase-tmpimage167` excluded from counts.
Churn TMPIMAGE166 probe (07:15:41) -> this probe scan (07:17:26):
`phase-assets159`, `phase-devsess28`, `phase-hangsynth120`, `phase-health160`, `phase-push222`, `phase-status132` gone vs TMPIMAGE166 census;
`phase-hangsynth121`, `phase-push223`, `phase-shafix79` dirs new at census snapshot vs TMPIMAGE166 census;
guard trio + ipa + muperfect unchanged;
ASSETS160 audit PRESENT at probe and at endprobe (logs 9, scratch ABSENT at both probe snapshots; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:17:26 -> 07:17:26: dir list none (29 -> 29 excl. own, listdir only, no new/gone);
sibling snapshots identical at probe vs endprobe (status133/release139/hangsynth121/shafix79/assets160/photorec26/push223/tmpimage167 identical audit/logs/scratch).

Disk watch: census-live DF_FREE_LIVE 7827406848 at probe
(census log). TMPIMAGE166 probe token 7837749248, TMPIMAGE165 probe token 7844392960, TMPIMAGE164 probe token 7852814336, TMPIMAGE163 probe token 7866617856, TMPIMAGE162 probe token 7867883520, ASSETS160 start token 7830740992, ASSETS160 end token 7830122496 carried here in arithmetic.
Arithmetic: 7827406848-7837749248=-10342400
Arithmetic: 7827406848-7844392960=-16986112
Arithmetic: 7827406848-7852814336=-25407488
Arithmetic: 7827406848-7866617856=-39211008
Arithmetic: 7827406848-7867883520=-40476672
Arithmetic: 7827406848-7830740992=-3334144
Arithmetic: 7827406848-7830122496=-2715648
Live free vs TMPIMAGE166 probe by -10342400 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7827406848 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7646029
- NONZERO_TOTAL_BYTES_DU 1366793053
- ALL_PHASE_DU_TOTAL 1367115884
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7827406848

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-166 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage167` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status133/release139/hangsynth121/shafix79/assets160/photorec26/push223 + own — hangsynth121/shafix79/push223 present scratch, status133/release139/assets160/photorec26 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa; phase-hangsynth121 briefed ACTIVE this lane (supersedes hangsynth120), now present 30889 B; phase-shafix79 briefed ACTIVE and present; phase-push223 briefed ACTIVE and present; phase-status133 briefed ACTIVE but no dir at snapshot; phase-release139 briefed ACTIVE but no dir at snapshot; phase-assets160 briefed ACTIVE but no dir at snapshot; phase-photorec26 briefed ACTIVE but no dir at snapshot).

## Delta vs TMPIMAGE166

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE166:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE166 census scan: `phase-assets159`, `phase-devsess28`, `phase-hangsynth120`, `phase-health160`, `phase-push222`, `phase-status132`.
New at census snapshot scan: `phase-hangsynth121`, `phase-push223`, `phase-shafix79`.
Changed continuing: none (guard/ipa/muperfect unchanged; remaining continuing dirs zero unchanged); hangsynth120 superseded by hangsynth121.
Phase dirs excl. own 32 -> 29 (-3; +3 new -6 gone = -3; scan snapshot 29, endprobe 29).
Depth≤2 nonzero total 7817689 -> 7646029 (-171660; gone nonzero -202549 (phase-assets159 56402 + phase-hangsynth120 39847 + phase-push222 2326 + phase-status132 103974),
new nonzero +30889 (phase-hangsynth121 30889 + phase-push223 0 + phase-shafix79 0),
guard/ipa/muperfect delta 0,
net -171660).
Arithmetic: 7646029-7817689=-171660
Arithmetic: 1366793053-1366964713=-171660
Arithmetic: 1367115884-1367287544=-171660
Arithmetic: 29-32=-3
Arithmetic: 5-8=-3
Arithmetic: 24-24=0
Arithmetic: 56402+39847+2326+103974=202549
Arithmetic: 202549-30889=171660
Arithmetic: 7817689-56402=7761287
Arithmetic: 7761287-39847=7721440
Arithmetic: 7721440-2326=7719114
Arithmetic: 7719114-103974=7615140
Arithmetic: 7615140+30889=7646029
Arithmetic: 1366964713-202549=1366762164
Arithmetic: 1366762164+30889=1366793053
Arithmetic: 11997+1668659+117808+30889+5816676=7646029
Arithmetic: 430722241+929689528+117808+30889+6232587=1366793053
Arithmetic: 1366793053+322831=1367115884
DU nonzero total 1366964713 -> 1366793053 (-171660). All-phase du
total 1367287544 -> 1367115884 (-171660). Zero count 24 -> 24
(depth≤2; gone zero devsess28/health160, new zero push223/shafix79, gone nonzero assets159/hangsynth120/push222/status132, new nonzero hangsynth121).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS160 audit PRESENT at probe and endprobe, scratch ABSENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:17:26. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.022h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.090h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.391h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.639h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.327h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.657h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.153h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.297h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.297h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.296h) |
| tmp/phase-hangsynth121 | 30889 | 30889 | 1 | 2026-12-12T07:16:52+02:00 | 2026-12-12T07:16:52+02:00 | ACTIVE briefed (<24h, 0.009h; new) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.296h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.578h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.290h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.291h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.290h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.157h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.943h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.841h) |
| tmp/phase-push223 | 0 | 0 | 0 | 2026-12-12T07:17:25+02:00 | 2026-12-12T07:17:25+02:00 | ACTIVE briefed (<24h, 0.000h; new; depth≤2 zero) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.242h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.242h) |
| tmp/phase-shafix79 | 0 | 0 | 0 | 2026-12-12T07:16:58+02:00 | 2026-12-12T07:16:58+02:00 | ACTIVE briefed (<24h, 0.008h; new; depth≤2 zero) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.241h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.241h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.454h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.841h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.941h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.251h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status133, tmp/phase-release139, tmp/phase-assets160, tmp/phase-photorec26 no dir at snapshot scan.
Endprobe churn: none 29 -> 29 excl. own (listdir only); sibling snapshots identical probe vs endprobe.
ASSETS160 sibling audit PRESENT at probe and at endprobe (42732 B, logs 9, scratch ABSENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7646029 B; nonzero `du -sb` total
1366793053 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367115884 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.200h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.578h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.343h old); touch newest 2026-12-11T19:50:13+02:00 (11.454h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:17:26+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE166/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:17:26+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE166 tokens
(untouched vs TMPIMAGE166); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.153 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.657 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.157 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:17:26+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.153h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.657h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.157h remaining). Live depth≤2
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
status133/release139/hangsynth121/shafix79/assets160/photorec26/push223/tmpimage167 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE166 hours 13.182/14.686/13.186 at
its probe, TMPIMAGE165 hours 13.209/14.713/13.213, TMPIMAGE164 hours 13.241/14.745/13.245, TMPIMAGE163 hours 13.275/14.779/13.278 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage167.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7646029,
NONZERO_TOTAL_BYTES_DU 1366793053, ALL_PHASE_DU_TOTAL 1367115884,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.153/14.657/13.157,
prior 13.182/14.686/13.186,
prior 13.209/14.713/13.213,
prior 13.241/14.745/13.245,
prior 13.275/14.779/13.278,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status133
tmp/phase-release139 tmp/phase-hangsynth121
tmp/phase-shafix79 tmp/phase-assets160
tmp/phase-photorec26 tmp/phase-push223
tmp/phase-tmpimage167
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-status132
tmp/stockxbl/xbl.elf,
delta arithmetic 7646029-7817689=-171660,
1366793053-1366964713=-171660, 1367115884-1367287544=-171660,
29-32=-3, 5-8=-3, 24-24=0,
7827406848, 7837749248, 7844392960, 7852814336,
-171660, 202549, 30889, -10342400,
12.200, 11.578, 11.454, 9.343,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage167-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage167/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage167-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage167-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage167-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage167-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage167.py`,
`logs/phase-tmpimage167-*.log`.
