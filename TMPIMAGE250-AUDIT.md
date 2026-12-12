# TMPIMAGE250 audit — `tmp/phase-*` census #250 (REPORT ONLY)
Lane TMPIMAGE250. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage250/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage250-*.log`.
Harness: `scripts/test-tmpimage250.py`.
Sources read: `TMPIMAGE249-AUDIT.md` (30 dirs excl. own scan, 5 nonzero
  7618277 B depth≤2 / 1366765301 B du, 25 zero, stale 0,
  stockxbl keeper 4194304 B; HOLD trio fd10 10.144h /
  drivers2 11.649h / pack10 10.148h remaining then at
  2026-12-12T10:17:57+02:00 probe, crossings TODAY
  2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00
  drivers2 / 2026-12-12T20:26:51+02:00 pack10,
  conditional 1366644356 B), `ASSETS239-AUDIT.md` sibling
  snapshot-or-absent (PRESENT 36993 at probe below, logs 10, scratch False).
Primary evidence: `logs/phase-tmpimage250-census.log` (probe
  2026-12-12T10:19:13+02:00, cutoff 2026-12-11T10:19:13+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
  logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status186 audit PRESENT 53084 logs 6 scratch False;
release212 audit ABSENT logs 1 scratch True;
hangsynth172 audit ABSENT logs 1 scratch True;
health230 audit ABSENT logs 16 scratch True;
assets239 audit PRESENT 36993 logs 10 scratch False;
pitgate41 audit ABSENT logs 0 scratch False;
push284 audit ABSENT logs 1 scratch True;
tmpimage250 audit ABSENT logs 1 scratch True;
tmpimage249 audit PRESENT 20571 logs 6 scratch False;
release211 audit PRESENT 30549 logs 5 scratch False;
hangsynth171 audit ABSENT logs 6 scratch False;
health229 audit PRESENT 21281 logs 19 scratch False;
push283 audit PRESENT 4562 logs 8 scratch False;
stocksess45 audit PRESENT 15289 logs 6 scratch False.
ACTIVE_NAMES phase-assets239 phase-hangsynth172 phase-health230 phase-pitgate41 phase-push284 phase-release212 phase-status186 phase-tmpimage250.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
 4 of 7 briefed slots excl. own (phase-hangsynth172, phase-health230, phase-push284, phase-release212 present; phase-assets239, phase-pitgate41, phase-status186 no dir at snapshot).
Own `phase-tmpimage250` excluded from counts.
Churn TMPIMAGE249 probe (2026-12-12T10:17:57+02:00) -> this probe scan (2026-12-12T10:19:13+02:00):
`phase-assets239`, `phase-hangsynth171`, `phase-health229`, `phase-status186` dirs gone vs TMPIMAGE249 census scan;
`phase-hangsynth172`, `phase-health230`, `phase-push284`, `phase-release212` dirs new at census snapshot scan vs TMPIMAGE249 census scan;
guard trio + ipa + muperfect unchanged;
ASSETS239 audit PRESENT 36993 at probe (logs 10, scratch False; was ABSENT at TMPIMAGE249 probe, snapshot only, may churn after probe).
Churn volatile during census minutes — snapshot only.
Endprobe churn: dir list 30 -> 30 excl. own (listdir only, no sizes; no added/gone at end re-check in census log).
Disk watch: census-live DF_FREE_LIVE 7300665344 at probe
(census log). TMPIMAGE249 probe token 7301431296.
Arithmetic: 7300665344-7301431296=-765952
Arithmetic: 7300276224-7301300224=-1024000
Arithmetic: 7300665344-7301300224=-634880
Arithmetic: 7300276224-7301431296=-1155072
Arithmetic: 7620692-7618277=2415
Arithmetic: 1366767716-1366765301=2415
Arithmetic: 1367090547-1367088132=2415
Arithmetic: 30-30=0
Arithmetic: 6-5=1
Arithmetic: 24-25=-1
Arithmetic: 5552-3137=2415
Arithmetic: 398+5154=5552
Arithmetic: 11997+1668659+5816676=7497332
Arithmetic: 11997+1668659+398+5154+117808+5816676=7620692
Arithmetic: 430722241+929689528+3137+117808+6232587=1366765301
Arithmetic: 430722241+929689528+398+5154+117808+6232587=1366767716
Arithmetic: 1366767716+322831=1367090547
Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Live free vs TMPIMAGE249 probe by -765952 B; DF volatile, no
per-lane attribution, re-measure live before any build. Notable:
7300665344 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 30
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 24
- NONZERO_TOTAL_BYTES_DEPTH2 7620692
- NONZERO_TOTAL_BYTES_DU 1366767716
- ALL_PHASE_DU_TOTAL 1367090547
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- DF_FREE_LIVE 7300665344
- DF_FREE_END 7300276224

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-249 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (24; incl. `phase-muperfect` du 322831 below
depth2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage250` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status186/release212/hangsynth172/health230/assets239/pitgate41/push284 + own — tmp/phase-status186 tmp/phase-release212 tmp/phase-hangsynth172 tmp/phase-health230 tmp/phase-assets239 tmp/phase-pitgate41 tmp/phase-push284 tmp/phase-tmpimage250 — 4 of 7 briefed present at snapshot scan: hangsynth172, health230, push284, release212);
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

## Delta vs TMPIMAGE249

Guard trio + `phase-ipa` + `phase-muperfect` unchanged at
depth≤2 and du (exact): `tmp/phase-fd10` 1668659
du 929689528, `tmp/phase-drivers2` 11997 du 430722241,
`tmp/phase-pack10` 5816676 du 6232587, `tmp/phase-ipa` 117808
du 117808, `tmp/phase-muperfect` 0 du 322831 — all
PRESENT-UNCHANGED (dir mtimes + depth≤2 sizes unchanged).
Newest reporting incl. depth≤2 dir entries as TMPIMAGE249:
drivers2 newest 2026-12-11T21:56:52+02:00 (`moorea-pristine/.git` depth2 dir),
fd10 newest 2026-12-11T20:26:13+02:00 (`work/edk2-conf` depth2
dir), muperfect newest 23:00:03. Sizes/du/dir mtimes identical;
guard crossings below govern.
Gone vs TMPIMAGE249 census scan: `phase-assets239`, `phase-hangsynth171`, `phase-health229`, `phase-status186`.
New at census snapshot scan: `phase-hangsynth172`, `phase-health230`, `phase-push284`, `phase-release212`.
Phase dirs excl. own 30 -> 30 (0; +4 new (hangsynth172, health230, push284, release212) -4 gone (assets239, hangsynth171, health229, status186) = 0; scan snapshot 30, census end 30).
Depth≤2 nonzero total 7618277 -> 7620692 (+2415; new nonzero +5552 (health230 398 + push284 5154),
gone nonzero -3137 (assets239 3137),
new zero +2 dirs (hangsynth172, release212),
gone zero -3 dirs (hangsynth171, health229, status186; net zero -1, net nonzero +1),
guard/ipa/muperfect delta 0,
net +2415).
DU nonzero total 1366765301 -> 1366767716 (+2415). All-phase du
total 1367088132 -> 1367090547 (+2415). Zero count 25 -> 24
(depth≤2; new zero hangsynth172/release212, new nonzero health230/push284, gone nonzero assets239, gone zero hangsynth171/health229/status186).
FD10/drivers2 du >> depth2 from deep trees below depth2.
Churn during census minutes is volatile — snapshot only.
Note ASSETS239 audit PRESENT 36993 at probe (logs 10, scratch False at census snapshot); snapshot-or-absent recorded, sibling may churn after. TMPIMAGE249 audit PRESENT at probe (20571 B, logs 6, scratch False). Status186 audit PRESENT 53084 at probe; release212 ABSENT at probe; health230 ABSENT at probe, hangsynth172 ABSENT at probe; assets239 PRESENT at probe; pitgate41 ABSENT at probe; push284 ABSENT at probe. Endprobe churn 0 (30 -> 30).
Briefed-ACTIVE absent dirs at scan: tmp/phase-assets239, tmp/phase-pitgate41, tmp/phase-status186 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-hangsynth172, tmp/phase-health230, tmp/phase-push284, tmp/phase-release212.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T10:19:13+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-amssrecover | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.052h) |
| tmp/phase-assets156 | 0 | 0 | 0 | 2026-12-12T07:12:01+02:00 | 2026-12-12T07:12:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 3.120h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.421h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 13.669h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.357h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | HOLD-not-stale (guard crossing 2026-12-12T21:56:52+02:00, 11.627h remaining) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:37+02:00, 10.123h remaining) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.327h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.327h) |
| tmp/phase-hang | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.326h) |
| tmp/phase-hangsynth172 | 0 | 0 | 0 | 2026-12-12T10:19:08+02:00 | 2026-12-12T10:19:08+02:00 | ZERO ACTIVE briefed (<24h, 0.001h) |
| tmp/phase-health230 | 398 | 398 | 1 | 2026-12-12T10:18:51+02:00 | 2026-12-12T10:18:51+02:00 | ACTIVE briefed nonzero (<24h, 0.006h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.326h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 14.607h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.320h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.321h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h, 11.320h du nonzero below depth2) |
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | HOLD-not-stale (guard crossing 2026-12-12T20:26:51+02:00, 10.127h remaining) |
| tmp/phase-preinj | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.973h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.871h) |
| tmp/phase-push284 | 5154 | 5154 | 2 | 2026-12-12T10:19:13+02:00 | 2026-12-12T10:19:13+02:00 | ACTIVE briefed nonzero (<24h, 0.000h) |
| tmp/phase-release212 | 0 | 0 | 0 | 2026-12-12T10:18:47+02:00 | 2026-12-12T10:18:47+02:00 | ZERO ACTIVE briefed (<24h, 0.007h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.272h) |
| tmp/phase-seclog | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.272h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.271h) |
| tmp/phase-taswin | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 11.271h) |
| tmp/phase-touch | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 14.484h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 10.871h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 12.971h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 9.281h) |

Briefed-ACTIVE absent dirs at scan: tmp/phase-assets239, tmp/phase-pitgate41, tmp/phase-status186 no dir at snapshot scan.
Briefed-ACTIVE present dirs at scan: tmp/phase-hangsynth172, tmp/phase-health230, tmp/phase-push284, tmp/phase-release212.
Endprobe churn: scan 30 -> census end 30 (no added/gone at end re-check; snapshot table above is scan counts).
ASSETS239 sibling audit PRESENT 36993 at probe (logs 10, scratch False at census snapshot); snapshot-or-absent recorded, sibling may churn after.

Totals: PHASE_DIRS_EXCL_OWN 30 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 depth≤2; briefed-ACTIVE dirs present
 4 of 7 briefed slots excl. own at snapshot scan; census end 30 excl. own).
Nonzero depth≤2 total 7620692 B; nonzero `du -sb` total
1366767716 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367090547 B). Oldest dir is
phase-drivers2 2026-12-11T19:05:26+02:00 (15.230h old);
oldest depth≤2 newest
(excl. guard-deep) is phase-ipa 2026-12-11T19:42:46+02:00 (14.607h old);
drivers2 newest incl. depth2 dir is 2026-12-11T21:56:52+02:00
(12.373h old); touch newest 2026-12-11T19:50:13+02:00 (14.484h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T10:19:13+02:00. All `du -sb` rc0, no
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

Carried from TMPIMAGE249/TMPIMAGE248/TMPRECLAIM1, re-timed live
at probe 2026-12-12T10:19:13+02:00 (hours-to-crossing recomputed from guard
crossing minus probe; live newest+24h computed from live
newest mtime). Guard trio byte-identical + dir-mtime-identical
+ depth≤2-identical (du identical too) to TMPIMAGE249 tokens
(untouched vs TMPIMAGE249); probe is BEFORE every crossing, so
verdict is HOLD, not STALE-SPEC, reclaimable now 0 B.

| Path | du -sb B (live, rc0) | Depth≤2 B | Guard crossing (TMPRECLAIM1) | Live newest+24h (depth≤2 newest) | Hours remaining at probe | Verdict now |
|---|---|---:|---|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 1668659 | 2026-12-12T20:26:37+02:00 | 2026-12-12T20:26:13+02:00 | 10.123 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 11997 | 2026-12-12T21:56:52+02:00 | 2026-12-12T21:56:52+02:00 | 11.627 | HOLD-not-stale |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 5816676 | 2026-12-12T20:26:51+02:00 | 2026-12-12T20:26:51+02:00 | 10.127 | HOLD-not-stale |

Arithmetic: 929689528+430722241=1360411769
Arithmetic: 1360411769+6232587=1366644356
Arithmetic: 1668659+11997+5816676=7497332
Total conditional reclaimable 1366644356 B — unchanged,
reclaimable NOW 0 B.

Crossing status: probe 2026-12-12T10:19:13+02:00 is before
2026-12-12T20:26:37+02:00 (fd10, 10.123h remaining),
before 2026-12-12T21:56:52+02:00 (drivers2, 11.627h remaining), and before
2026-12-12T20:26:51+02:00 (pack10, 10.127h remaining). Live depth≤2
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
status186/release212/hangsynth172/health230/assets239/pitgate41/push284/tmpimage250 unless superseded explicitly); G4 path ≠ tmp/stockxbl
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
re-census then. Prior TMPIMAGE249 hours 10.144/11.649/10.148 at its probe, TMPIMAGE248 hours 10.171/11.675/10.175 carried for continuity.

## Harness / seed / cleanup

`scripts/test-tmpimage250.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, 1366644356 token, plus totals above:
PHASE_DIRS_EXCL_OWN 30, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 24 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7620692,
NONZERO_TOTAL_BYTES_DU 1366767716, ALL_PHASE_DU_TOTAL 1367090547,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
conditional total 1366644356 + arithmetic tokens,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
guard crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00, hours
remaining 10.123/11.627/10.127,
prior 10.144/11.649/10.148,
HOLD-not-stale, STALE-SPEC,
RECLAIMABLE-GUARD-SPEC, reclaim-after-crossings+G1..G6 token,
ACTIVE dirname tokens tmp/phase-status186
tmp/phase-release212 tmp/phase-hangsynth172
tmp/phase-health230 tmp/phase-assets239
tmp/phase-pitgate41 tmp/phase-push284
tmp/phase-tmpimage250
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa
tmp/stockxbl/xbl.elf,
delta arithmetic 7620692-7618277=2415,
1366767716-1366765301=2415, 1367090547-1367088132=2415,
30-30=0, 6-5=1, 24-25=-1,
7300665344, 7301431296, 7300276224, 7301300224,
-765952, -1024000, -634880, -1155072, 2415, 398, 5154, 5552, 3137, 53084, 36993, 20571, 15.230, 14.607, 14.484, 12.373,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304).

- Normal: PASS rc0 (`logs/phase-tmpimage250-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage250/seed-audit.md`,
  size token flipped 1366644356→1366644357, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage250-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage250-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage250-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage250-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage250.py`,
`logs/phase-tmpimage250-*.log`.
