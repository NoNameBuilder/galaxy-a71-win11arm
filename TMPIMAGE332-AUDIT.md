# TMPIMAGE332 audit — `tmp/phase-*` census #332 (REPORT ONLY)
Lane TMPIMAGE332. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage332/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage332-*.log`.
Harness: `scripts/test-tmpimage332.py`.
Sources read: `TMPIMAGE331-AUDIT.md` (4 dirs excl. own 33975 B,
trio ABSENT, stockxbl keeper + pit 389 B —
331 snapshot: 3 nonzero 33975 B depth≤2, 1 ZERO, stale 0).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage332-census.log` (probe
  2026-12-12T14:31:52+02:00, cutoff 2026-12-11T14:31:52+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`, acpi/ counted for hangsynth218):
status231 audit PRESENT-root 50610 logs 4 scratch True;
release291 audit PRESENT-root 32361 logs 0 scratch False;
hangsynth218 audit PRESENT-acpi 99634 logs 0 scratch True;
shafix109 audit PRESENT-root 6506 logs 6 scratch True;
assets312 audit ABSENT logs 0 scratch True;
fuzz3 audit ABSENT logs 0 scratch True;
push332 audit ABSENT logs 0 scratch False;
tmpimage332 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-assets312 phase-fuzz3 phase-hangsynth218 phase-push332 phase-release291 phase-shafix109 phase-status231 phase-tmpimage332.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
5 of 7 briefed slots excl. own (phase-assets312 phase-fuzz3 phase-hangsynth218 phase-shafix109 phase-status231 present).
Briefed-ACTIVE absent excl. own at scan: phase-release291 (audit PRESENT-root 32361, scratch False at probe), phase-push332 (audit ABSENT, scratch False at probe).
Own `phase-tmpimage332` excluded from counts.
End churn in census log: none (5 -> 5 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Disk watch: census-live DF_FREE_LIVE 48794836992 at probe
 (census log). TMPIMAGE331 probe token 48810819584.
DF_FREE_END 48794607616 at census end.
Arithmetic: 70506-33975=36531
Arithmetic: 33975-70506=-36531
Arithmetic: 6420126-6345207=74919
Arithmetic: 6345207-6420126=-74919
Arithmetic: 5-4=1
Arithmetic: 4-3=1
Arithmetic: 3-4=-1
Arithmetic: 1-1=0
Arithmetic: 0-1=-1
Arithmetic: 1-0=1
Arithmetic: 48794836992-48810819584=-15982592
Arithmetic: 48810819584-48794836992=15982592
Arithmetic: 48794607616-48794836992=-229376
Arithmetic: 48794836992-48794607616=229376
Arithmetic: 48794607616-48833155072=-38547456
Arithmetic: 48833155072-48794607616=38547456
Arithmetic: 6409197-59577=6349620
Arithmetic: 59577-6409197=-6349620
Live free vs TMPIMAGE331 probe by -15982592 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
48794836992 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 5
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 1
- NONZERO_TOTAL_BYTES_DEPTH2 70506
- NONZERO_TOTAL_BYTES_DU 6420126
- ALL_PHASE_DU_TOTAL 6420126
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 48794836992
- DF_FREE_END 48794607616

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-331 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (1).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage332` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status231/release291/hangsynth218/shafix109/assets312/fuzz3/push332 + own — tmp/phase-status231 tmp/phase-release291 tmp/phase-hangsynth218 tmp/phase-shafix109 tmp/phase-assets312 tmp/phase-fuzz3 tmp/phase-push332 tmp/phase-tmpimage332 — 5 of 7 briefed present at snapshot scan: phase-assets312 phase-fuzz3 phase-hangsynth218 phase-shafix109 phase-status231);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING. Not-briefed present at scan: none (all 5 present dirs are briefed ACTIVE; phase-hangsynth218 ZERO briefed ACTIVE <24h).

Derived ACTIVE live at probe: status231 audit PRESENT-root 50610 logs 4 scratch True; release291 audit PRESENT-root 32361 logs 0 scratch False; hangsynth218 audit PRESENT-acpi 99634 logs 0 scratch True; shafix109 audit PRESENT-root 6506 logs 6 scratch True; assets312 audit ABSENT logs 0 scratch True; fuzz3 audit ABSENT logs 0 scratch True; push332 audit ABSENT logs 0 scratch False; tmpimage332 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE331

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Phase dirs excl. own 4 -> 5 (+1; snapshot/volatility, briefed absent slots above may appear/disappear — lanes in flight at probe; release291/push332 absent at scan, no unexpected stale dirs).
Depth≤2 nonzero total 33975 -> 70506 (+36531; nonzero dirs 3 -> 4, zero dirs 1 -> 1).
DU nonzero total 6345207 -> 6420126 (+74919). All-phase du
total 6345207 -> 6420126 (+74919). Zero count 1 -> 1
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (5 -> 5).
Briefed set change vs TMPIMAGE331: status231 unchanged, release291 replaces release289, hangsynth218 replaces hangsynth217, shafix109 added (health295 dropped), assets312 replaces assets311, fuzz3 unchanged, push332 replaces push331, tmpimage332 replaces tmpimage331; no not-briefed dirs present at scan.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T14:31:52+02:00. Files = depth≤2
file count this lane. Note: phase-fuzz3 newest
2026-12-12T14:31:52+02:00 equals probe timestamp
(concurrent sibling write during scan; age rounds to -0.000h).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-assets312 | 2648 | 2648 | 1 | 2026-12-12T14:31:49+02:00 | 2026-12-12T14:31:49+02:00 | ACTIVE (briefed, nonzero <24h, 0.001h) |
| tmp/phase-fuzz3 | 6409197 | 59577 | 7 | 2026-12-12T14:31:35+02:00 | 2026-12-12T14:31:52+02:00 | ACTIVE (briefed, nonzero <24h, -0.000h) |
| tmp/phase-hangsynth218 | 0 | 0 | 0 | 2026-12-12T14:31:23+02:00 | 2026-12-12T14:31:23+02:00 | ZERO ACTIVE (briefed, depth≤2 size 0, 0.008h) |
| tmp/phase-shafix109 | 6506 | 6506 | 1 | 2026-12-12T14:31:44+02:00 | 2026-12-12T14:31:47+02:00 | ACTIVE (briefed, nonzero <24h, 0.001h) |
| tmp/phase-status231 | 1775 | 1775 | 1 | 2026-12-12T14:31:47+02:00 | 2026-12-12T14:31:47+02:00 | ACTIVE (briefed, nonzero <24h, 0.001h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-assets312, tmp/phase-fuzz3, tmp/phase-hangsynth218, tmp/phase-shafix109, tmp/phase-status231.
Briefed-ACTIVE absent dirs at scan: tmp/phase-release291, tmp/phase-push332 (excl. own).
Endprobe churn: scan 5 -> census end 5 (no added/gone at end re-check; snapshot table above is scan counts).
Not-briefed present: none.

Totals: PHASE_DIRS_EXCL_OWN 5 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 1 depth≤2; briefed-ACTIVE dirs present
5 of 7 briefed slots excl. own at snapshot scan; census end 5 excl. own).
Nonzero depth≤2 total 70506 B; nonzero `du -sb` total
6420126 B (depth≤2 differs from du: fuzz3 below-depth2 bytes 6349620).
Oldest dir is phase-hangsynth218 2026-12-12T14:31:23+02:00 (by dir mtime);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T14:31:52+02:00. All `du -sb` rc0, no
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
reclaimable NOW 0 B. Remaining expected live only: 5 phase-* dirs present above (incl. 1 ZERO dirs; briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage332.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 5, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 1 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 70506,
NONZERO_TOTAL_BYTES_DU 6420126, ALL_PHASE_DU_TOTAL 6420126,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status231
tmp/phase-release291
tmp/phase-hangsynth218
tmp/phase-shafix109 tmp/phase-assets312
tmp/phase-fuzz3 tmp/phase-push332
tmp/phase-tmpimage332
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 70506-33975=36531,
33975-70506=-36531,
6420126-6345207=74919,
6345207-6420126=-74919,
5-4=1,
4-5=-1,
1-1=0,
48794836992, 48810819584, 48794607616,
-15982592, 15982592, -229376,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage332-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage332/seed-audit.md`,
  size token flipped 70506→70507, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage332-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage332-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage332-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage332-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage332.py`,
`logs/phase-tmpimage332-*.log`.
