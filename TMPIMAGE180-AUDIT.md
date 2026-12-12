# TMPIMAGE180 audit — `tmp/phase-*` census #180 (REPORT ONLY)

Lane TMPIMAGE180. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage180/` (census script, removed
at end, verified absent). Logs: `logs/phase-tmpimage180-*.log`.
Harness: `scripts/test-tmpimage180.py`.

Sources read: `TMPIMAGE179-AUDIT.md` (30 dirs excl. own, 6 nonzero
7652797 B depth≤2 / 1366799821 B du, 24 zero, stale 0,
stockxbl keeper 4194304 B; HOLD trio fd10 12.825h /
drivers2 14.329h / pack10 12.829h remaining then at
2026-12-12T07:37:07+02:00 probe, crossings TODAY
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
drivers2 / 2026-12-12T20:26:51+02:00 pack10,
conditional 1366644356 B), `ASSETS172-AUDIT.md` sibling
snapshot-or-absent (ABSENT at lane-start read attempt,
ABSENT at probe and at endprobe this lane, logs 3, scratch PRESENT;
see below).
Primary evidence: `logs/phase-tmpimage180-census.log` (probe
2026-12-12T07:39:10+02:00, cutoff 2026-12-11T07:39:10+02:00;
end listdir re-check in same log 2026-12-12T07:39:11+02:00,
names/mtimes only, no sizes). Endprobe time in census log ENDPROBE_TIME.

Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count):
status140 audit PRESENT 43451 logs 2 scratch PRESENT;
release149 audit PRESENT 28038 logs 0 scratch PRESENT;
hangsynth128 audit ABSENT logs 1 scratch PRESENT;
health168 audit ABSENT logs 16 scratch PRESENT;
assets172 audit ABSENT logs 3 scratch PRESENT;
devsess30 audit PRESENT 19125 logs 7 scratch ABSENT;
push232 audit PRESENT 4274 logs 3 scratch ABSENT;
tmpimage180 audit ABSENT logs 1 scratch PRESENT;
ACTIVE_NAMES phase-status140 phase-release149 phase-hangsynth128 phase-health168 phase-assets172 phase-devsess30 phase-push232 phase-tmpimage180.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
5 of 7 briefed slots excl. own (assets172/hangsynth128/health168/release149/status140 present; devsess30/push232 no dir at snapshot).
Own `phase-tmpimage180` excluded from counts.
Churn TMPIMAGE179 probe (07:37:07) -> this probe scan (07:39:10):
`phase-assets171`, `phase-release148` dirs gone vs TMPIMAGE179 census;
`phase-assets172`, `phase-health168`, `phase-push233`, `phase-release149` dirs new at census snapshot vs TMPIMAGE179 census;
guard trio + ipa + muperfect unchanged;
ASSETS172 audit ABSENT at lane-start read, at probe (logs 3, scratch PRESENT) and at endprobe (same; sibling snapshot-or-absent, may churn after probe — snapshot only).
Churn volatile during census minutes — snapshot only.
Endprobe churn 07:39:10 -> 07:39:11: dir list unchanged (32 -> 32 excl. own, listdir only, no new/gone);
sibling snapshots probe vs endprobe identical for all (audit/size/logs/scratch identical).

Disk watch: census-live DF_FREE_LIVE 7763193856 at probe
(census log). TMPIMAGE179 probe token 7766089728, TMPIMAGE178 probe token 7765405696, TMPIMAGE177 probe token 7772409856, TMPIMAGE176 probe token 7776866304, TMPIMAGE175 probe token 7779987456, TMPIMAGE174 probe token 7786213376, TMPIMAGE173 probe token 7791624192, TMPIMAGE172 probe token 7800160256, TMPIMAGE171 probe token 7805325312, TMPIMAGE170 probe token 7810498560, TMPIMAGE169 probe token 7817240576, TMPIMAGE168 probe token 7826722816, TMPIMAGE167 probe token 7827406848, TMPIMAGE166 probe token 7837749248, TMPIMAGE165 probe token 7844392960, TMPIMAGE164 probe token 7852814336, TMPIMAGE163 probe token 7866617856, TMPIMAGE162 probe token 7867883520 carried here in arithmetic.
Arithmetic: 7763193856-7766089728=-2895872
Arithmetic: 7763193856-7765405696=-2211840
Arithmetic: 7763193856-7772409856=-9216000
Live free vs TMPIMAGE179 probe by -2895872 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7763193856 token carried for next census.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 32
- NONZERO_PHASE_DIRS_LIVE 9
- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_TOTAL_BYTES_DEPTH2 7710930
- NONZERO_TOTAL_BYTES_DU 1366857954
- ALL_PHASE_DU_TOTAL 1367180785
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7763193856

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-179 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (23; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage180` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status140/release149/hangsynth128/health168/assets172/devsess30/push232 + own — status140/release149/hangsynth128/health168/assets172 present, devsess30/push232 no dir at snapshot);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale), EXCEPT fd10/drivers2/pack10
use TMPRECLAIM1/TMPIMAGE24 guard times — probe < crossing =
HOLD-not-stale (below), probe past crossing + untouched would
be STALE-SPEC (below); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. All other
<24h dirs are ACTIVE-UNKNOWN, conservatively not candidates
this lane (incl. phase-ipa; phase-push233 not briefed, <24h ACTIVE-UNKNOWN).

## Delta vs TMPIMAGE179

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE179:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE179 census scan: `phase-assets171`, `phase-release148`.
New at census snapshot scan: `phase-assets172`, `phase-health168`, `phase-push233`, `phase-release149`.
Changed continuing: `phase-hangsynth128` 34919 -> 58673 (+23754, files 1 -> 2, ACTIVE briefed).
Phase dirs excl. own 30 -> 32 (+2; +4 new (assets172, health168, push233, release149) -2 gone (assets171, release148) = +2; scan snapshot 32, endprobe 32).
Depth≤2 nonzero total 7652797 -> 7710930 (+58133; gone nonzero -2738 (phase-assets171 2738),
new nonzero +37117 (3548 (phase-assets172 3548), 2929 (phase-health168 2929), 2215 (phase-push233 2215), 28425 (phase-release149 28425)),
changed continuing +23754 (phase-hangsynth128),
new zero +0 dirs,
gone zero -1 dir (phase-release148) counted in zero delta below,
guard/ipa/muperfect delta 0,
net +58133).
Arithmetic: 7710930-7652797=58133
Arithmetic: 1366857954-1366799821=58133
Arithmetic: 1367180785-1367122652=58133
Arithmetic: 32-30=2
Arithmetic: 9-6=3
Arithmetic: 23-24=-1
Arithmetic: 7652797+58133=7710930
Arithmetic: 1366799821+58133=1366857954
Arithmetic: 1367122652+58133=1367180785
Arithmetic: 3548+2929+2215+28425=37117
Arithmetic: 58673-34919=23754
Arithmetic: -2738+37117+23754=58133
Arithmetic: 1668659+11997+117808+5816676+3548+58673+2929+2215+28425=7710930
Arithmetic: 929689528+430722241+117808+6232587+3548+58673+2929+2215+28425=1366857954
Arithmetic: 1366857954+322831=1367180785
DU nonzero total 1366799821 -> 1366857954 (+58133). All-phase du
total 1367122652 -> 1367180785 (+58133). Zero count 24 -> 23
(depth≤2; gone zero release148, gone nonzero assets171, new nonzero assets172/health168/push233/release149).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS172 audit ABSENT at lane-start read, at probe and at endprobe, scratch PRESENT at both probe snapshots; snapshot values above govern.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 07:39:10. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.384h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.452h) |
| tmp/phase-assets172 | 3548 | 3548 | 1 | 2026-12-12T07:38:20+02:00 | 2026-12-12T07:38:20+02:00 | ACTIVE briefed (<24h, 0.014h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.754h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.001h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.690h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 14.295h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 12.791h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.660h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.659h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.658h) |
| tmp/phase-hangsynth128 | 58673 | 58673 | 2 | 2026-12-12T07:38:14+02:00 | 2026-12-12T07:38:14+02:00 | ACTIVE briefed (<24h, 0.016h) |
| tmp/phase-health168 | 2929 | 2929 | 2 | 2026-12-12T07:37:54+02:00 | 2026-12-12T07:37:54+02:00 | ACTIVE briefed (<24h, 0.021h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.658h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 11.940h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.652h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.653h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 8.652h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 12.795h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.305h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.203h) |
| tmp/phase-push233 | 2215 | 2215 | 1 | 2026-12-12T07:39:10+02:00 | 2026-12-12T07:39:10+02:00 | ACTIVE-UNKNOWN (<24h, 0.000h, not briefed) |
| tmp/phase-release149 | 28425 | 28425 | 1 | 2026-12-12T07:38:56+02:00 | 2026-12-12T07:38:56+02:00 | ACTIVE briefed (<24h, 0.004h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.604h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.604h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.604h) |
| tmp/phase-status140 | 0 | 0 | 0 | 2026-12-12T07:36:57+02:00 | 2026-12-12T07:36:57+02:00 | ZERO ACTIVE briefed (<24h, 0.037h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.603h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.816h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 8.203h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.303h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.613h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-devsess30 tmp/phase-push232 no dir at snapshot scan.
Endprobe churn: +0 32 -> 32 excl. own (listdir only, no new/gone); sibling snapshots identical probe vs endprobe.
ASSETS172 sibling audit ABSENT at lane-start read, at probe and at endprobe (logs 3, scratch PRESENT at both probe snapshots); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 32 (NONZERO_PHASE_DIRS_LIVE 9,
ZERO_PHASE_DIRS_LIVE 23 depth≤2; briefed-ACTIVE dirs present
5 of 7 briefed slots excl. own at snapshot scan).
Nonzero depth≤2 total 7710930 B; nonzero `du -sb` total
1366857954 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367180785 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (12.562h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (11.940h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(9.705h old); touch newest 2026-12-11T19:50:13+02:00 (11.816h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T07:39:10+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE179/TMPIMAGE20/TMPRECLAIM1, re-timed live
at probe 2026-12-12T07:39:10+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE179 tokens
(untouched vs TMPIMAGE179); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 12.791 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 14.295 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 12.795 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T07:39:10+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 12.791h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 14.295h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 12.795h remaining). Live depth≤2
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
status140/release149/hangsynth128/health168/assets172/devsess30/push232/tmpimage180 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE179 hours 12.825/14.329/12.829 at its probe, TMPIMAGE178 hours 12.853/14.357/12.857, TMPIMAGE177 hours 12.877/14.381/12.881 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage180.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 32, NONZERO_PHASE_DIRS_LIVE 9,
ZERO_PHASE_DIRS_LIVE 23 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7710930,
NONZERO_TOTAL_BYTES_DU 1366857954, ALL_PHASE_DU_TOTAL 1367180785,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 12.791/14.295/12.795,
prior 12.825/14.329/12.829,
prior 12.853/14.357/12.857,
prior 12.877/14.381/12.881,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status140
tmp/phase-release149 tmp/phase-hangsynth128
tmp/phase-health168 tmp/phase-assets172
tmp/phase-devsess30 tmp/phase-push232
tmp/phase-tmpimage180
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-push233
tmp/stockxbl/xbl.elf,
delta arithmetic 7710930-7652797=58133,
1366857954-1366799821=58133, 1367180785-1367122652=58133,
32-30=2, 9-6=3, 23-24=-1,
7763193856, 7766089728, 7765405696, 7772409856,
58133, -2895872,
12.562, 11.940, 11.816, 9.705,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage180-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage180/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage180-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage180-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage180-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage180-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage180.py`,
`logs/phase-tmpimage180-*.log`.
