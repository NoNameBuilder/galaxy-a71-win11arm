# TMPIMAGE330 audit — `tmp/phase-*` census #330 (REPORT ONLY)
Lane TMPIMAGE330. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage330/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage330-*.log`.
Harness: `scripts/test-tmpimage330.py`.
Sources read: `TMPIMAGE329-AUDIT.md` (4 dirs excl. own 24226881 B,
trio ABSENT, stockxbl keeper + pit 389 B —
329 snapshot: 4 nonzero 24226881 B depth≤2, 0 ZERO, stale 0).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage330-census.log` (probe
  2026-12-12T14:27:40+02:00, cutoff 2026-12-11T14:27:40+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`, acpi/ counted for hangsynth217):
status230 audit PRESENT-root 55609 logs 4 scratch False;
release289 audit PRESENT-root 31447 logs 1 scratch True;
hangsynth217 audit PRESENT-acpi 97787 logs 4 scratch False;
health295 audit ABSENT logs 16 scratch True;
assets310 audit ABSENT logs 4 scratch True;
fuzzfix2 audit PRESENT-root 8200 logs 6 scratch True;
push330 audit PRESENT-root 5085 logs 4 scratch False;
tmpimage330 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-assets310 phase-fuzzfix2 phase-hangsynth217 phase-health295 phase-push330 phase-release289 phase-status230 phase-tmpimage330.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed slots excl. own (phase-assets310 phase-fuzzfix2 phase-health295 phase-release289 present).
Briefed-ACTIVE absent excl. own at scan: phase-status230 (audit PRESENT-root 55609, scratch False at probe), phase-hangsynth217 (audit PRESENT-acpi 97787, scratch False at probe), phase-push330 (audit PRESENT-root 5085, scratch False at probe).
Own `phase-tmpimage330` excluded from counts.
End churn in census log: none (4 -> 4 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern. Successor probe (status231/release290/hangsynth218/health296/assets311/fuzzfix3/push331/tmpimage331): all audit ABSENT logs 0 scratch False at probe, none present.
Disk watch: census-live DF_FREE_LIVE 48885100544 at probe
 (census log). TMPIMAGE329 probe token 48947052544.
DF_FREE_END 48885067776 at census end.
Arithmetic: 24180057-24226881=-46824
Arithmetic: 24226881-24180057=46824
Arithmetic: 24651810-24728063=-76253
Arithmetic: 24728063-24651810=76253
Arithmetic: 4-4=0
Arithmetic: 4-4=0
Arithmetic: 0-0=0
Arithmetic: 48885100544-48947052544=-61952000
Arithmetic: 48947052544-48885100544=61952000
Arithmetic: 48885067776-48885100544=-32768
Arithmetic: 48885100544-48885067776=32768
Arithmetic: 48885067776-48947052544=-61984768
Arithmetic: 48885100544-48946921472=-61820928
Arithmetic: 48946921472-48885100544=61820928
Arithmetic: 48885100544-6454370304=42430730240
Arithmetic: 24619298-24147545=471753
Arithmetic: 24619298-24646510=-27212
Arithmetic: 24147545-24145328=2217
Live free vs TMPIMAGE329 probe by -61952000 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
48885100544 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 4
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 0
- NONZERO_TOTAL_BYTES_DEPTH2 24180057
- NONZERO_TOTAL_BYTES_DU 24651810
- ALL_PHASE_DU_TOTAL 24651810
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 48885100544
- DF_FREE_END 48885067776

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-329 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (0).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage330` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status230/release289/hangsynth217/health295/assets310/fuzzfix2/push330 + own — tmp/phase-status230 tmp/phase-release289 tmp/phase-hangsynth217 tmp/phase-health295 tmp/phase-assets310 tmp/phase-fuzzfix2 tmp/phase-push330 tmp/phase-tmpimage330 — 4 of 7 briefed present at snapshot scan: phase-assets310 phase-fuzzfix2 phase-health295 phase-release289; no derive-live successor present);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING.

Derived ACTIVE live at probe: status230 audit PRESENT-root 55609 logs 4 scratch False; release289 audit PRESENT-root 31447 logs 1 scratch True; hangsynth217 audit PRESENT-acpi 97787 logs 4 scratch False; health295 audit ABSENT logs 16 scratch True; assets310 audit ABSENT logs 4 scratch True; fuzzfix2 audit PRESENT-root 8200 logs 6 scratch True; push330 audit PRESENT-root 5085 logs 4 scratch False; tmpimage330 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE329

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Phase dirs excl. own 4 -> 4 (+0; snapshot/volatility, briefed absent slots above may appear/disappear — lanes in flight at probe; status230/hangsynth217/push330 absent at scan, no unexpected stale dirs).
Depth≤2 nonzero total 24226881 -> 24180057 (-46824; nonzero dirs 4 -> 4, zero dirs 0 -> 0).
DU nonzero total 24728063 -> 24651810 (-76253). All-phase du
total 24728063 -> 24651810 (-76253). Zero count 0 -> 0
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (4 -> 4).
Briefed set change vs TMPIMAGE329: status230 unchanged, release289 unchanged, hangsynth217 unchanged, health295 replaces health294, assets310 replaces assets309, fuzzfix2 unchanged, push330 unchanged, tmpimage330 replaces tmpimage329; no derive-live successor present at probe.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T14:27:40+02:00. Files = depth≤2
file count this lane. Note: phase-fuzzfix2 newest
2026-12-12T14:27:41+02:00 recorded 1s after probe timestamp
(concurrent sibling write during scan; age rounds to 0.000h).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-assets310 | 28528 | 28528 | 4 | 2026-12-12T14:27:09+02:00 | 2026-12-12T14:27:09+02:00 | ACTIVE (briefed, nonzero <24h, 0.009h) |
| tmp/phase-fuzzfix2 | 24619298 | 24147545 | 28 | 2026-12-12T14:27:19+02:00 | 2026-12-12T14:27:41+02:00 | ACTIVE (briefed, nonzero <24h, 0.000h) |
| tmp/phase-health295 | 739 | 739 | 1 | 2026-12-12T14:26:54+02:00 | 2026-12-12T14:26:55+02:00 | ACTIVE (briefed, nonzero <24h, 0.013h) |
| tmp/phase-release289 | 3245 | 3245 | 1 | 2026-12-12T14:25:06+02:00 | 2026-12-12T14:25:06+02:00 | ACTIVE (briefed, nonzero <24h, 0.043h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-assets310, tmp/phase-fuzzfix2, tmp/phase-health295, tmp/phase-release289.
Briefed-ACTIVE absent dirs at scan: tmp/phase-status230, tmp/phase-hangsynth217, tmp/phase-push330 (excl. own).
Endprobe churn: scan 4 -> census end 4 (no added/gone at end re-check; snapshot table above is scan counts).
Not-briefed present: none.

Totals: PHASE_DIRS_EXCL_OWN 4 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 0 depth≤2; briefed-ACTIVE dirs present
4 of 7 briefed slots excl. own at snapshot scan; census end 4 excl. own).
Nonzero depth≤2 total 24180057 B; nonzero `du -sb` total
24651810 B (depth≤2 differs from du: fuzzfix2 below-depth2 bytes 471753).
Oldest dir is phase-release289 2026-12-12T14:25:06+02:00 (0.043h old by newest);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T14:27:40+02:00. All `du -sb` rc0, no
timeout/partial (DU_PARTIALS [] in census log).

## KEEPER and FILE

`tmp/stockxbl` PRESENT (isdir), `tmp/stockxbl/xbl.elf`
PRESENT, 4194304 B, mtime 2024-02-29T09:57:41+02:00
(preserved stock mtime, not activity). STOCKXBL_PRESENT True,
STOCKXBL_XBL_ELF_PRESENT True. KEEPER — LIVE build input,
NEVER a candidate, excluded from all phase-* counts/totals.

FILE: `tmp/phase-flash-pit.txt` PRESENT file, 389 B, mtime 2026-12-11T20:10:06+02:00. Pit dump file, excluded from phase-* dir counts/totals, not a stale candidate this lane.

## Stale-candidate spec list (coordinator decides — NONE)

No dir meets STALE-CANDIDATE (not-active/keeper AND >24h):
every live phase-* dir is briefed ACTIVE or ZERO <24h by dir
mtime and by newest depth≤2 mtime (exact mtimes in table).
Spec list empty:

| Path | Size B (du / depth≤2) |
|---|---:|
| (none) | 0 |

STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0
(0 B on either measure
). Nothing deleted this lane.
Unexpected nonzero stale dirs: NONE (exact list empty).

## Cleanup note (no deletion by this lane)

Trio fd10/drivers2/pack10 + ipa + muperfect ABSENT before this
lane via user-ordered extreme cleanup (main agent 2026-12-12
~13:41+02:00) — not deleted by this lane. Reclaim conditional
now 0 B, crossings MOOT (no longer
govern, dirs gone). Total conditional reclaimable 0 B —
reclaimable NOW 0 B. Remaining expected live only: 4 phase-* dirs present above (incl. 0 ZERO dirs; briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage330.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 4, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 0 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 24180057,
NONZERO_TOTAL_BYTES_DU 24651810, ALL_PHASE_DU_TOTAL 24651810,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status230
tmp/phase-release289
tmp/phase-hangsynth217
tmp/phase-health295 tmp/phase-assets310
tmp/phase-fuzzfix2 tmp/phase-push330
tmp/phase-tmpimage330
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 24180057-24226881=-46824,
24226881-24180057=46824,
24651810-24728063=-76253,
24728063-24651810=76253,
4-4=0,
0-0=0,
48885100544, 48947052544, 6454370304,
-61952000, 61952000, 42430730240,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage330-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage330/seed-audit.md`,
  size token flipped 24180057→24180058, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage330-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage330-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage330-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage330-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage330.py`,
`logs/phase-tmpimage330-*.log`.
