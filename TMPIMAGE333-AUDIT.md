# TMPIMAGE333 audit — `tmp/phase-*` census #333 (REPORT ONLY)
Lane TMPIMAGE333. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage333/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage333-*.log`.
Harness: `scripts/test-tmpimage333.py`.
Sources read: `TMPIMAGE332-AUDIT.md` (5 dirs excl. own 70506 B,
trio ABSENT, stockxbl keeper + pit 389 B —
332 snapshot: 4 nonzero 70506 B depth≤2, 1 ZERO, stale 0).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage333-census.log` (probe
  2026-12-12T14:34:29+02:00, cutoff 2026-12-11T14:34:29+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`, acpi/ counted for hangsynth218):
status231 audit PRESENT-root 52919 logs 6 scratch False;
release291 audit PRESENT-root 32361 logs 5 scratch False;
hangsynth218 audit PRESENT-acpi 104473 logs 7 scratch False;
health296 audit PRESENT-root 20892 logs 17 scratch True;
assets312 audit PRESENT-root 31366 logs 10 scratch False;
fuzz3 audit ABSENT logs 2 scratch True;
push332 audit ABSENT logs 0 scratch True;
tmpimage333 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-assets312 phase-fuzz3 phase-hangsynth218 phase-health296 phase-push332 phase-release291 phase-status231 phase-tmpimage333.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-fuzz3 phase-health296 phase-push332 present).
Briefed-ACTIVE absent excl. own at scan: phase-status231 (audit PRESENT-root 52919, scratch False at probe), phase-release291 (audit PRESENT-root 32361, scratch False at probe), phase-hangsynth218 (audit PRESENT-acpi 104473, scratch False at probe), phase-assets312 (audit PRESENT-root 31366, scratch False at probe).
Own `phase-tmpimage333` excluded from counts.
End churn in census log: none (3 -> 3 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Disk watch: census-live DF_FREE_LIVE 48715964416 at probe
 (census log). TMPIMAGE332 probe token 48794836992.
DF_FREE_END 48731131904 at census end.
Arithmetic: 54097-70506=-16409
Arithmetic: 70506-54097=16409
Arithmetic: 6403210-6420126=-16916
Arithmetic: 6420126-6403210=16916
Arithmetic: 3-5=-2
Arithmetic: 5-3=2
Arithmetic: 1-4=-3
Arithmetic: 4-1=3
Arithmetic: 2-1=1
Arithmetic: 1-2=-1
Arithmetic: 48715964416-48794836992=-78872576
Arithmetic: 48794836992-48715964416=78872576
Arithmetic: 48731131904-48715964416=15167488
Arithmetic: 48715964416-48731131904=-15167488
Arithmetic: 48731131904-48794607616=-63475712
Arithmetic: 48794607616-48731131904=63475712
Arithmetic: 48731131904-48833155072=-102023168
Arithmetic: 6403210-54097=6349113
Arithmetic: 54097-6403210=-6349113
Live free vs TMPIMAGE332 probe by -78872576 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
48715964416 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 3
- NONZERO_PHASE_DIRS_LIVE 1
- ZERO_PHASE_DIRS_LIVE 2
- NONZERO_TOTAL_BYTES_DEPTH2 54097
- NONZERO_TOTAL_BYTES_DU 6403210
- ALL_PHASE_DU_TOTAL 6403210
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 48715964416
- DF_FREE_END 48731131904

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-332 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage333` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status231/release291/hangsynth218/health296/assets312/fuzz3/push332 + own — tmp/phase-status231 tmp/phase-release291 tmp/phase-hangsynth218 tmp/phase-health296 tmp/phase-assets312 tmp/phase-fuzz3 tmp/phase-push332 tmp/phase-tmpimage333 — 3 of 7 briefed present at snapshot scan: phase-fuzz3 phase-health296 phase-push332);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING. Not-briefed present at scan: none (all 3 present dirs are briefed ACTIVE; phase-health296 and phase-push332 ZERO briefed ACTIVE <24h).

Derived ACTIVE live at probe: status231 audit PRESENT-root 52919 logs 6 scratch False; release291 audit PRESENT-root 32361 logs 5 scratch False; hangsynth218 audit PRESENT-acpi 104473 logs 7 scratch False; health296 audit PRESENT-root 20892 logs 17 scratch True; assets312 audit PRESENT-root 31366 logs 10 scratch False; fuzz3 audit ABSENT logs 2 scratch True; push332 audit ABSENT logs 0 scratch True; tmpimage333 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE332

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Phase dirs excl. own 5 -> 3 (-2; snapshot/volatility, briefed absent slots above may appear/disappear — lanes in flight at probe; status231/release291/hangsynth218/assets312 absent at scan, no unexpected stale dirs).
Depth≤2 nonzero total 70506 -> 54097 (-16409; nonzero dirs 4 -> 1, zero dirs 1 -> 2).
DU nonzero total 6420126 -> 6403210 (-16916). All-phase du
total 6420126 -> 6403210 (-16916). Zero count 1 -> 2
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (3 -> 3).
Briefed set change vs TMPIMAGE332: status231 unchanged, release291 unchanged, hangsynth218 unchanged, health296 replaces shafix109, assets312 unchanged, fuzz3 unchanged, push332 unchanged, tmpimage333 replaces tmpimage332; no not-briefed dirs present at scan.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T14:34:29+02:00. Files = depth≤2
file count this lane. Note: phase-fuzz3 newest
2026-12-12T14:34:29+02:00 equals probe timestamp
(concurrent sibling write during scan; age rounds to -0.000h).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-fuzz3 | 6403210 | 54097 | 7 | 2026-12-12T14:34:20+02:00 | 2026-12-12T14:34:29+02:00 | ACTIVE (briefed, nonzero <24h, -0.000h) |
| tmp/phase-health296 | 0 | 0 | 0 | 2026-12-12T14:32:56+02:00 | 2026-12-12T14:32:56+02:00 | ZERO ACTIVE (briefed, depth≤2 size 0, 0.026h) |
| tmp/phase-push332 | 0 | 0 | 0 | 2026-12-12T14:32:14+02:00 | 2026-12-12T14:32:14+02:00 | ZERO ACTIVE (briefed, depth≤2 size 0, 0.037h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-fuzz3, tmp/phase-health296, tmp/phase-push332.
Briefed-ACTIVE absent dirs at scan: tmp/phase-status231, tmp/phase-release291, tmp/phase-hangsynth218, tmp/phase-assets312 (excl. own).
Endprobe churn: scan 3 -> census end 3 (no added/gone at end re-check; snapshot table above is scan counts).
Not-briefed present: none.

Totals: PHASE_DIRS_EXCL_OWN 3 (NONZERO_PHASE_DIRS_LIVE 1,
ZERO_PHASE_DIRS_LIVE 2 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 3 excl. own).
Nonzero depth≤2 total 54097 B; nonzero `du -sb` total
6403210 B (depth≤2 differs from du: fuzz3 below-depth2 bytes 6349113).
Oldest dir is phase-push332 2026-12-12T14:32:14+02:00 (by dir mtime);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T14:34:29+02:00. All `du -sb` rc0, no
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
every live phase-* dir is briefed ACTIVE, ZERO briefed ACTIVE <24h, or briefed ACTIVE by dir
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
reclaimable NOW 0 B. Remaining expected live only: 3 phase-* dirs present above (incl. 2 ZERO dirs; briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage333.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 3, NONZERO_PHASE_DIRS_LIVE 1,
ZERO_PHASE_DIRS_LIVE 2 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 54097,
NONZERO_TOTAL_BYTES_DU 6403210, ALL_PHASE_DU_TOTAL 6403210,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status231
tmp/phase-release291
tmp/phase-hangsynth218
tmp/phase-health296 tmp/phase-assets312
tmp/phase-fuzz3 tmp/phase-push332
tmp/phase-tmpimage333
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 54097-70506=-16409,
70506-54097=16409,
6403210-6420126=-16916,
6420126-6403210=16916,
3-5=-2,
5-3=2,
1-4=-3,
4-1=3,
2-1=1,
1-2=-1,
48715964416, 48794836992, 48731131904,
-78872576, 78872576, 15167488,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage333-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage333/seed-audit.md`,
  size token flipped 54097→54098, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage333-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage333-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage333-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage333-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage333.py`,
`logs/phase-tmpimage333-*.log`.
