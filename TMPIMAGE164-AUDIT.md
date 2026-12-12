# TMPIMAGE164 audit — `tmp/phase-*` census #164 (REPORT ONLY)

Lane TMPIMAGE164. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; Deep walk indicator not collected this
lane per depth≤2 cap, `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage164/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage164-*.log`.
Harness: `scripts/test-tmpimage164.py`.

Sources read: `TMPIMAGE163-AUDIT.md` (29 dirs excl. own, 8 nonzero
7696738 B depth≤2 / 1366843762 B du, 21 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 13.275h /
drivers2 14.779h / pack10 13.278h remaining then at
2026-12-12T07:10:08+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS157-AUDIT.md` sibling
snapshot-or-absent (PRESENT 55169 B at probe and at endprobe
this lane, logs 9, scratch ABSENT; see below).
Primary evidence: `logs/phase-tmpimage164-census.log` (probe
2026-12-12T07:12:10+02:00, cutoff 2026-12-11T07:12:10+02:00;
end listdir re-check in same log 2026-12-12T07:12:11+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status131 audit PRESENT 48476 logs 2 scratch PRESENT;
release136 audit PRESENT 27084 logs 6 scratch ABSENT;
hangsynth120 audit ABSENT logs 0 scratch ABSENT
(`HANGSYNTH120-AUDIT.md` / `acpi/HANGSYNTH120-AUDIT.md`);
shafix78 audit ABSENT logs 4 scratch PRESENT;
assets157 audit PRESENT 55169 logs 9 scratch ABSENT;
stocksess28 audit ABSENT logs 0 scratch ABSENT;
push221 audit ABSENT logs 0 scratch PRESENT;
tmpimage164 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status131 phase-release136 phase-hangsynth120 phase-shafix78 phase-assets157 phase-stocksess28 phase-push221 phase-tmpimage164.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (push221 present 0 B, shafix78 present 0 B, status131 present 6382 B; release136/hangsynth120/assets157/stocksess28 no dir at snapshot).
Own `phase-tmpimage164` excluded from counts.
Churn TMPIMAGE163 probe (07:10:08) -> this probe scan (07:12:10):
`phase-hangsynth119`, `phase-health158`, `phase-push220` gone vs TMPIMAGE163 census;
`phase-push221`, `phase-shafix78`, `phase-status131` dirs new at census snapshot vs TMPIMAGE163 census;
`phase-assets156` continuing changed 2985 B -> 0 B;
guard trio + ipa + muperfect unchanged;
ASSETS157 audit PRESENT at probe (logs 9, scratch ABSENT) and at endprobe (logs 9, scratch ABSENT; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:12:10 -> 07:12:11: dir list none (29 -> 29 excl. own, listdir only, no new/gone);
sibling snapshots identical at probe vs endprobe except status131 audit 48476 -> 48516 (+40 B, still growing); release136/hangsynth120/shafix78/assets157/stocksess28/push221/tmpimage164 identical (audit/logs/scratch identical).

Disk watch: census-live DF_FREE_LIVE 7852814336 at probe
(census log). TMPIMAGE163 probe token 7866617856, TMPIMAGE162 probe token 7867883520, TMPIMAGE161 probe token 7876157440, TMPIMAGE160 probe token 7876366336, TMPIMAGE159 probe token 7886258176, TMPIMAGE158 probe token 7891591168, TMPIMAGE157 probe token 7893991424, TMPIMAGE156 probe token 7903961088, TMPIMAGE155 probe token 7908208640, TMPIMAGE154 probe token 7909314560, TMPIMAGE153 probe token 7908319232, TMPIMAGE152 probe token 7922634752, TMPIMAGE151 probe token 7930617856, TMPIMAGE150 probe token 7932739584, TMPIMAGE149 probe token 7938396160, TMPIMAGE148 probe token 7947882496, TMPIMAGE147 probe token 7954300928, TMPIMAGE146 probe token 7961772032, TMPIMAGE145 probe token 7967043584, TMPIMAGE144 probe token 7968624640, TMPIMAGE143 probe token 7971840000, TMPIMAGE142 probe token 7979261952, TMPIMAGE141 probe token 7990595584, TMPIMAGE140 probe token 7992934400 carried here in arithmetic.
Arithmetic: 7852814336-7866617856=-13803520
Arithmetic: 7852814336-7867883520=-15069184
Arithmetic: 7852814336-7876157440=-23343104
Arithmetic: 7852814336-7876366336=-23552000
Arithmetic: 7852814336-7886258176=-33443840
Arithmetic: 7852814336-7891591168=-38776832
Arithmetic: 7852814336-7893991424=-41177088
Arithmetic: 7852814336-7903961088=-51146752
Arithmetic: 7852814336-7908208640=-55394304
Arithmetic: 7852814336-7909314560=-56500224
Arithmetic: 7852814336-7908319232=-55504896
Arithmetic: 7852814336-7922634752=-69820416
Arithmetic: 7852814336-7930617856=-77803520
Arithmetic: 7852814336-7932739584=-79925248
Arithmetic: 7852814336-7938396160=-85581824
Arithmetic: 7852814336-7947882496=-95068160
Arithmetic: 7852814336-7954300928=-101486592
Arithmetic: 7852814336-7961772032=-108957696
Arithmetic: 7852814336-7967043584=-114229248
Arithmetic: 7852814336-7968624640=-115810304
Arithmetic: 7852814336-7971840000=-119025664
Arithmetic: 7852814336-7979261952=-126447616
Arithmetic: 7852814336-7990595584=-137781248
Arithmetic: 7852814336-7992934400=-140120064
Arithmetic: 7852814336-7866617856=-13803520
Live free vs TMPIMAGE163 probe by -13803520 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7852814336 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 29
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7621522
- NONZERO_TOTAL_BYTES_DU 1366768546
- ALL_PHASE_DU_TOTAL 1367091377
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7852814336

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-163 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage164` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status131/release136/hangsynth120/shafix78/assets157/stocksess28/push221 + own — status131/shafix78/push221 present scratch, release136/hangsynth120/assets157/stocksess28 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa, not briefed ACTIVE this lane; phase-status131 briefed ACTIVE and present; phase-release136 briefed ACTIVE but no dir at snapshot; phase-hangsynth120 briefed ACTIVE but no dir at snapshot; phase-shafix78 briefed ACTIVE and present; phase-assets157 briefed ACTIVE but no dir at snapshot; phase-stocksess28 briefed ACTIVE but no dir at snapshot; phase-push221 briefed ACTIVE and present).

## Delta vs TMPIMAGE163

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE163:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE163 census scan: `phase-hangsynth119`, `phase-health158`, `phase-push220`.
New at census snapshot scan: `phase-push221`, `phase-shafix78`, `phase-status131`.
Changed: `phase-assets156` 2985 -> 0 (continuing, -2985).
Phase dirs excl. own 29 -> 29 (+0; +3 new -3 gone = +0; scan snapshot 29, endprobe 29).
Depth≤2 nonzero total 7696738 -> 7621522 (-75216; gone nonzero -78613 (phase-hangsynth119 50500 + phase-health158 18925 + phase-push220 9188),
new nonzero +6382 (phase-push221 0 + phase-shafix78 0 + phase-status131 6382),
continuing changed -2985 (phase-assets156 2985 -> 0),
guard/ipa/muperfect delta 0,
net -75216).
Arithmetic: 7621522-7696738=-75216
Arithmetic: 1366768546-1366843762=-75216
Arithmetic: 1367091377-1367166593=-75216
Arithmetic: 29-29=0
Arithmetic: 5-8=-3
Arithmetic: 24-21=3
Arithmetic: 78613-6382=72231
Arithmetic: 72231+2985=75216
Arithmetic: 50500+18925+9188=78613
Arithmetic: 0+0+6382=6382
Arithmetic: 7696738-78613=7618125
Arithmetic: 7618125+6382=7624507
Arithmetic: 7624507-2985=7621522
Arithmetic: 1366843762-78613=1366765149
Arithmetic: 1366765149+6382=1366771531
Arithmetic: 1366771531-2985=1366768546
Arithmetic: 1367166593-78613=1367087980
Arithmetic: 1367087980+6382=1367094362
Arithmetic: 1367094362-2985=1367091377
Arithmetic: 11997+1668659+117808+5816676+6382=7621522
Arithmetic: 430722241+929689528+117808+6232587+6382=1366768546
Arithmetic: 1366768546+322831=1367091377
Arithmetic: 7497332+117808=7615140
Arithmetic: 1366644356+117808=1366762164
DU nonzero total 1366843762 -> 1366768546 (-75216). All-phase du
total 1367166593 -> 1367091377 (-75216). Zero count 21 -> 24
(depth≤2; gone nonzero hangsynth119/health158/push220, new zero push221/shafix78, new nonzero status131, changed assets156 nonzero->zero).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS157 audit PRESENT at probe and endprobe, scratch ABSENT at both; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:12:10. Files = depth≤2
file count this lane (no Deep column, see header).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.934h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.003h; continuing changed 2985->0) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.304h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.551h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.240h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.745h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 13.241h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.210h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.209h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.208h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.208h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.490h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.202h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.204h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.202h; du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 13.245h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.855h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.753h) |
| tmp/phase-push221 | 0 | 0 | 0 | 2026-12-12T07:11:07+02:00 | 2026-12-12T07:11:07+02:00 | ACTIVE briefed (<24h, 0.017h; new) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.154h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.154h) |
| tmp/phase-shafix78 | 0 | 0 | 0 | 2026-12-12T07:11:43+02:00 | 2026-12-12T07:11:43+02:00 | ACTIVE briefed (<24h, 0.008h; new) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.154h) |
| tmp/phase-status131 | 6382 | 6382 | 1 | 2026-12-12T07:10:35+02:00 | 2026-12-12T07:10:35+02:00 | ACTIVE briefed (<24h, 0.026h; new) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.153h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.366h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 7.753h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.854h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.163h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-release136 tmp/phase-hangsynth120 tmp/phase-assets157 tmp/phase-stocksess28 no dir at snapshot scan.
Endprobe churn: none 29 -> 29 excl. own (listdir only); sibling snapshots identical probe vs endprobe except status131 audit 48476->48516.
ASSETS157 sibling audit PRESENT at probe and at endprobe (logs 9, scratch ABSENT at both); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 29 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7621522 B; nonzero `du -sb` total
1366768546 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367091377 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.112h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.490h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.255h old); touch newest 2026-12-11T19:50:13+02:00 (11.366h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:12:10+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE163/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:12:10+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE163 tokens
(untouched vs TMPIMAGE163); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 13.241 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.745 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 13.245 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:12:10+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 13.241h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.745h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 13.245h remaining). Live depth≤2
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
status131/release136/hangsynth120/shafix78/assets157/stocksess28/push221/tmpimage164 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE163 hours 13.275/14.779/13.278 at
its probe, TMPIMAGE162 hours 13.307/14.812/13.311, TMPIMAGE161 hours 13.334/14.839/13.338, TMPIMAGE160 hours 13.359/14.863/13.363, TMPIMAGE159 hours 13.383/14.887/13.386, TMPIMAGE158 hours 13.409/14.913/13.413, TMPIMAGE157 hours 13.434/14.938/13.438, TMPIMAGE156 hours 13.459/14.963/13.463, TMPIMAGE155 hours 13.490/14.994/13.494, TMPIMAGE154 hours 13.511/15.015/13.515, TMPIMAGE153 hours 13.542/15.046/13.546, TMPIMAGE152 hours 13.565/15.069/13.569, TMPIMAGE151 hours 13.590/15.094/13.594, TMPIMAGE150 hours 13.616/15.120/13.620, TMPIMAGE149 hours 13.636/15.140/13.640, TMPIMAGE148 hours 13.663/15.167/13.667, TMPIMAGE147 hours 13.691/15.196/13.695, TMPIMAGE146 hours 13.714/15.218/13.718, TMPIMAGE145 hours 13.739/15.243/13.742, TMPIMAGE144 hours 13.761/15.266/13.765, TMPIMAGE143 hours 13.784/15.289/13.788, TMPIMAGE142 hours 13.812/15.316/13.816 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage164.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 29, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7621522,
NONZERO_TOTAL_BYTES_DU 1366768546, ALL_PHASE_DU_TOTAL 1367091377,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 13.241/14.745/13.245,
prior 13.275/14.779/13.278,
prior 13.307/14.812/13.311,
prior 13.334/14.839/13.338,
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
ACTIVE dirname tokens tmp/phase-status131
tmp/phase-release136 tmp/phase-hangsynth120
tmp/phase-shafix78 tmp/phase-assets157
tmp/phase-stocksess28 tmp/phase-push221
tmp/phase-tmpimage164
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-assets156
tmp/phase-hangsynth119 tmp/phase-health158 tmp/phase-push220
tmp/stockxbl/xbl.elf,
delta arithmetic 7621522-7696738=-75216,
1366768546-1366843762=-75216, 1367091377-1367166593=-75216,
29-29=0, 5-8=-3, 24-21=3,
7852814336, 7866617856, 7867883520, 7876157440, 7876366336, 7886258176, 7891591168, 7893991424, 7903961088, 7908208640, 7909314560, 7908319232, 7922634752, 7930617856, 7932739584, 7938396160, 7947882496, 7954300928, 7961772032, 7967043584, 7968624640, 7971840000, 7979261952, 7990595584, 7992934400,
-75216, 78613, 6382, -13803520,
12.112, 11.490, 11.366, 9.255,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage164-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage164/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage164-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage164-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage164-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage164-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage164.py`,
`logs/phase-tmpimage164-*.log`.
