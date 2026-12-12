# TMPIMAGE205 audit — `tmp/phase-*` census #205 (REPORT ONLY)

Lane TMPIMAGE205. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage205/` (census script, removed
at end, verified absent; project scratch ABSENT at endprobe where noted below for siblings).
Logs: `logs/phase-tmpimage205-*.log`.
Harness: `scripts/test-tmpimage205.py`.

Sources read: `TMPIMAGE204-AUDIT.md` (32 dirs excl. own, 7 nonzero
 7674756 B depth≤2 / 1366821780 B du, 25 zero, stale 0,
 stockxbl keeper 4194304 B; HOLD trio fd10 12.023h /
 drivers2 13.527h / pack10 12.027h remaining then at
 2026-12-12T08:25:14+02:00 probe, crossings TODAY
 2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
 drivers2 / 2026-12-12T20:26:51+02:00 pack10,
 conditional 1366644356 B), `ASSETS198-AUDIT.md` sibling
 snapshot-or-absent (PRESENT at probe 24161 B, logs 9, scratch ABSENT, PRESENT at endprobe 24161 B, logs 9, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage205-census.log` (probe
 2026-12-12T08:26:57+02:00, cutoff 2026-12-11T08:26:57+02:00;
 end listdir re-check in same log 2026-12-12T08:26:58+02:00,
 names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
 logs = `logs/phase-<stem>-*.log` count):
status158 audit PRESENT 48872 logs 4 scratch ABSENT;
release174 audit PRESENT 32132 logs 2 scratch PRESENT;
hangsynth145 audit ABSENT logs 1 scratch PRESENT;
health192 audit ABSENT logs 15 scratch PRESENT;
assets198 audit PRESENT 24161 logs 9 scratch ABSENT;
photorec33 audit PRESENT 12519 logs 2 scratch ABSENT;
push251 audit ABSENT logs 2 scratch PRESENT;
tmpimage205 audit ABSENT logs 1 scratch PRESENT.
ACTIVE_NAMES phase-status158 phase-release174 phase-hangsynth145 phase-health192 phase-assets198 phase-photorec33 phase-push251 phase-tmpimage205.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 4 of 7 briefed slots excl. own (hangsynth145, health192, push251, release174 present; assets198, photorec33, status158 no dir at snapshot).
Own `phase-tmpimage205` excluded from counts.
Churn TMPIMAGE204 probe (2026-12-12T08:25:14+02:00) -> this probe scan (2026-12-12T08:26:57+02:00):
`phase-assets198`, `phase-hangsynth144`, `phase-health191`, `phase-push250`, `phase-status158` dirs gone vs TMPIMAGE204 census;
`phase-hangsynth145`, `phase-health192`, `phase-push251` dirs new at census snapshot vs TMPIMAGE204 census;
guard trio + ipa + muperfect unchanged;
ASSETS198 audit PRESENT at probe (24161 B, logs 9, scratch ABSENT) and at endprobe (24161 B, logs 9, scratch ABSENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 2026-12-12T08:26:57+02:00 -> 2026-12-12T08:26:58+02:00: dir list 30 -> 30 excl. own (+0, listdir only, no sizes);
sibling snapshots probe vs endprobe differ only release174 logs 2 -> 3 (all other stems identical).
Endprobe siblings: status158 audit PRESENT 48872 logs 4 scratch ABSENT; release174 audit PRESENT 32132 logs 3 scratch PRESENT; hangsynth145 audit ABSENT logs 1 scratch PRESENT; health192 audit ABSENT logs 15 scratch PRESENT; assets198 audit PRESENT 24161 logs 9 scratch ABSENT; photorec33 audit PRESENT 12519 logs 2 scratch ABSENT; push251 audit ABSENT logs 2 scratch PRESENT; tmpimage205 audit ABSENT logs 1 scratch PRESENT.

Disk watch: census-live DF_FREE_LIVE 7591329792 at probe
(census log). TMPIMAGE204 probe token 7601770496, TMPIMAGE203 probe token 7609696256, TMPIMAGE202 probe token 7616290816, TMPIMAGE201 probe token 7625621504, TMPIMAGE200 probe token 7628812288, TMPIMAGE199 probe token 7632617472, TMPIMAGE198 probe token 7644282880, TMPIMAGE197 probe token 7643394048, TMPIMAGE196 probe token 7655653376, TMPIMAGE195 probe token 7659597824, TMPIMAGE194 probe token 7668420608, TMPIMAGE193 probe token 7670980608, TMPIMAGE192 probe token 7678676992, TMPIMAGE191 probe token 7659601920, TMPIMAGE190 probe token 7688757248, TMPIMAGE189 probe token 7702106112, TMPIMAGE188 probe token 7712190464, TMPIMAGE187 probe token 7719309312, TMPIMAGE186 probe token 7721402368, TMPIMAGE185 probe token 7729848320, TMPIMAGE184 probe token 7729963008, TMPIMAGE183 probe token 7738093568, TMPIMAGE182 probe token 7739711488, TMPIMAGE181 probe token 7757783040, TMPIMAGE180 probe token 7763193856 carried here in arithmetic.
Arithmetic: 7591329792-7601770496=-10440704
Arithmetic: 7591329792-7609696256=-18366464
Arithmetic: 7591329792-7616290816=-24961024
Arithmetic: 7591329792-7625621504=-34291712
Arithmetic: 7591329792-7628812288=-37482496
Arithmetic: 7591329792-7632617472=-41287680
Arithmetic: 7591329792-7644282880=-52953088
Arithmetic: 7591329792-7643394048=-52064256
Arithmetic: 7591329792-7655653376=-64323584
Arithmetic: 7591329792-7659597824=-68268032
Arithmetic: 7591329792-7668420608=-77090816
Arithmetic: 7591329792-7670980608=-79650816
Arithmetic: 7591329792-7678676992=-87347200
Arithmetic: 7591329792-7659601920=-68272128
Arithmetic: 7591329792-7688757248=-97427456
Arithmetic: 7591329792-7702106112=-110776320
Arithmetic: 7591329792-7712190464=-120860672
Arithmetic: 7591329792-7719309312=-127979520
Arithmetic: 7591329792-7721402368=-130072576
Arithmetic: 7591329792-7729848320=-138518528
Arithmetic: 7591329792-7729963008=-138633216
Arithmetic: 7591329792-7738093568=-146763776
Arithmetic: 7591329792-7739711488=-148381696
Arithmetic: 7591329792-7757783040=-166453248
Arithmetic: 7591329792-7763193856=-171864064
Arithmetic: 7647313-7674756=-27443
Arithmetic: 1366794337-1366821780=-27443
Arithmetic: 1367117168-1367144611=-27443
Arithmetic: 30-32=-2
Arithmetic: 6-7=-1
Arithmetic: 24-25=-1
Arithmetic: 7674756-59616+41+32132=7647313
Arithmetic: 3385+50340+5891=59616
Arithmetic: 11997+1668659+41+117808+5816676+32132=7647313
Arithmetic: 430722241+929689528+41+117808+6232587+32132=1366794337
Arithmetic: 1366794337+322831=1367117168
Live free vs TMPIMAGE204 probe by -10440704 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
 7591329792 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7647313
- NONZERO_TOTAL_BYTES_DU 1366794337
- ALL_PHASE_DU_TOTAL 1367117168
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7591329792

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-204 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2, and briefed present hangsynth145/push251 zero).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage205` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status158/release174/hangsynth145/health192/assets198/photorec33/push251 + own — hangsynth145/health192/push251/release174 present, status158/assets198/photorec33 no dir at snapshot);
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

## Delta vs TMPIMAGE204

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE204:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE204 census scan: `phase-assets198`, `phase-hangsynth144`, `phase-health191`, `phase-push250`, `phase-status158`.
New at census snapshot scan: `phase-hangsynth145`, `phase-health192`, `phase-push251`.
Changed continuing: guard/ipa/muperfect delta 0; release174 0 -> 32132 B depth≤2/du.
Phase dirs excl. own 32 -> 30 (-2; +3 new (hangsynth145, health192, push251) -5 gone (assets198, hangsynth144, health191, push250, status158) = -2; scan snapshot 30, endprobe 30).
Depth≤2 nonzero total 7674756 -> 7647313 (-27443; gone nonzero -59616 (assets198 3385, hangsynth144 50340, status158 5891),
new nonzero +41 (health192 41),
changed continuing +32132 (release174 0->32132),
gone zero -2 dirs (phase-health191, phase-push250),
new zero +2 dirs (phase-hangsynth145, phase-push251),
release174 zero->nonzero -1 zero dir,
guard/ipa/muperfect delta 0,
net -27443).
Arithmetic: 7647313-7674756=-27443
Arithmetic: 1366794337-1366821780=-27443
Arithmetic: 1367117168-1367144611=-27443
Arithmetic: 30-32=-2
Arithmetic: 6-7=-1
Arithmetic: 24-25=-1
Arithmetic: 7674756-59616+41+32132=7647313
Arithmetic: 3385+50340+5891=59616
DU nonzero total 1366821780 -> 1366794337 (-27443). All-phase du
total 1367144611 -> 1367117168 (-27443). Zero count 25 -> 24
(depth≤2; gone zero health191/push250, new zero hangsynth145/push251, release174 zero->nonzero, new nonzero health192, gone nonzero assets198/hangsynth144/status158).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS198 audit PRESENT at probe and at endprobe, scratch ABSENT at both census snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T08:26:57+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.181h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 1.249h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.550h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.798h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.486h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 13.498h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 11.994h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.456h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.456h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.455h) |
| tmp/phase-hangsynth145 | 0 | 0 | 0 | 2026-12-12T08:26:18+02:00 | 2026-12-12T08:26:18+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.011h) |
| tmp/phase-health192 | 41 | 41 | 1 | 2026-12-12T08:26:48+02:00 | 2026-12-12T08:26:48+02:00 | ACTIVE briefed (<24h, 0.003h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.455h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 12.736h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.449h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.450h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 9.448h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 11.998h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.102h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.000h) |
| tmp/phase-push251 | 0 | 0 | 0 | 2026-12-12T08:25:54+02:00 | 2026-12-12T08:25:54+02:00 | ACTIVE briefed ZERO depth≤2 (<24h, 0.017h) |
| tmp/phase-release174 | 32132 | 32132 | 1 | 2026-12-12T08:25:17+02:00 | 2026-12-12T08:26:06+02:00 | ACTIVE briefed (<24h, 0.014h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.401h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.400h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.400h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.400h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.612h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.000h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.100h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.410h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-status158 tmp/phase-assets198 tmp/phase-photorec33 no dir at snapshot scan.
Endprobe churn: +0 30 -> 30 excl. own (listdir only); sibling snapshots probe vs endprobe differ only release174 logs 2 -> 3.
ASSETS198 sibling audit PRESENT at probe and at endprobe (24161 B, logs 9, scratch ABSENT at both census snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 4 of 7 briefed slots excl. own at snapshot scan; endprobe 30 excl. own).
Nonzero depth≤2 total 7647313 B; nonzero `du -sb` total
 1366794337 B (fd10 + drivers2 deep trees dominate; muperfect
 du 322831 below depth2 excluded from nonzero-depth2 total —
 incl. it all-phase du total 1367117168 B). Oldest dir is
 phase-drivers2 2026-12-11T19:05:26+02:00 (13.359h old);
 oldest depth≤2 newest
 (excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (12.736h old);
 drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
 (10.501h old); touch newest 2026-12-11T19:50:13+02:00 (12.612h old);
 every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T08:26:57+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE204/TMPIMAGE203/TMPRECLAIM1, re-timed live
at probe 2026-12-12T08:26:57+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE204 tokens
(untouched vs TMPIMAGE204); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 11.994 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 13.498 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 11.998 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T08:26:57+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 11.994h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 13.498h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 11.998h remaining). Live depth≤2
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
status158/release174/hangsynth145/health192/assets198/photorec33/push251/tmpimage205 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
checkfix 20:39:06, winhostspec 21:20:57, drivers2 guard 21:56:52) —
re-census then. Prior TMPIMAGE204 hours 12.023/13.527/12.027 at its probe, TMPIMAGE203 hours 12.059/13.564/12.063, TMPIMAGE202 hours 12.083/13.588/12.087, TMPIMAGE201 hours 12.110/13.614/12.114, TMPIMAGE200 hours 12.138/13.642/12.142 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage205.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7647313,
NONZERO_TOTAL_BYTES_DU 1366794337, ALL_PHASE_DU_TOTAL 1367117168,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 11.994/13.498/11.998,
prior 12.023/13.527/12.027,
prior 12.059/13.564/12.063,
prior 12.083/13.588/12.087,
prior 12.110/13.614/12.114,
prior 12.138/13.642/12.142,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status158
tmp/phase-release174 tmp/phase-hangsynth145
tmp/phase-health192 tmp/phase-assets198
tmp/phase-photorec33 tmp/phase-push251
tmp/phase-tmpimage205
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-status158 tmp/phase-push250
tmp/phase-assets198 tmp/phase-hangsynth144 tmp/phase-health191
tmp/phase-hangsynth145 tmp/phase-health192 tmp/phase-push251
tmp/stockxbl/xbl.elf,
delta arithmetic 7647313-7674756=-27443,
1366794337-1366821780=-27443, 1367117168-1367144611=-27443,
30-32=-2, 6-7=-1, 24-25=-1,
7591329792, 7601770496, 7609696256, 7616290816, 7625621504, 7628812288, 7632617472, 7644282880, 7643394048, 7655653376, 7659597824, 7668420608, 7670980608, 7678676992, 7659601920, 7688757248, 7702106112, 7712190464, 7719309312, 7721402368, 7729848320, 7729963008, 7738093568, 7739711488, 7757783040, 7763193856,
-10440704, -27443, 13.359, 12.736, 12.612, 10.501,
24161, 48872, 32132, 12519,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage205-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage205/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage205-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage205-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage205-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage205-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage205.py`,
`logs/phase-tmpimage205-*.log`.
