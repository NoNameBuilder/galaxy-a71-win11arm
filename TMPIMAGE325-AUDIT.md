# TMPIMAGE325 audit — `tmp/phase-*` census #325 (REPORT ONLY)
Lane TMPIMAGE325. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage325/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage325-*.log`.
Harness: `scripts/test-tmpimage325.py`.
Sources read: `TMPIMAGE324-AUDIT.md` (4 dirs excl. own 16807377 B,
2 nonzero 16807377 B depth≤2 / 16835312 B du, 2 zero, stale 0,
stockxbl keeper 4194304 B; trio ABSENT DELETED-BY-USER-ORDER,
conditional 0 B crossings MOOT, pit file 389 B — 324 snapshot).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage325-census.log` (probe
  2026-12-12T14:15:01+02:00, cutoff 2026-12-11T14:15:01+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`, acpi/ counted for hangsynth215):
status228 audit PRESENT-root 65312 logs 2 scratch True;
release285 audit ABSENT logs 0 scratch False;
hangsynth215 audit PRESENT-acpi 79766 logs 5 scratch False;
health292 audit ABSENT logs 7 scratch True;
assets306 audit PRESENT-root 29333 logs 4 scratch True;
fuzz2 audit ABSENT logs 2 scratch True;
push327 audit PRESENT-root 4810 logs 9 scratch False;
tmpimage325 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-assets306 phase-fuzz2 phase-health292 phase-status228 phase-tmpimage325.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed slots excl. own (phase-assets306 phase-fuzz2 phase-health292 phase-status228 present).
Briefed-ACTIVE absent excl. own at scan: phase-release285 (audit ABSENT, scratch False at probe), phase-hangsynth215 (audit PRESENT-acpi 79766, scratch False at probe), phase-push327 (audit PRESENT-root 4810, scratch False at probe).
Own `phase-tmpimage325` excluded from counts.
End churn in census log: none (4 -> 4 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern. Note phase-fuzz2 live-growing during probe (du-depth2 63494 B); totals snapshot only.
Disk watch: census-live DF_FREE_LIVE 48160034816 at probe
 (census log). TMPIMAGE324 probe token 48433418240.
DF_FREE_END 48160018432 at census end.
Arithmetic: 25226407-16807377=8419030
Arithmetic: 16807377-25226407=-8419030
Arithmetic: 25289901-16835312=8454589
Arithmetic: 16835312-25289901=-8454589
Arithmetic: 4-4=0
Arithmetic: 3-2=1
Arithmetic: 48160034816-48433418240=-273383424
Arithmetic: 48160034816-6454370304=41705664512
Arithmetic: 48160018432-48160034816=-16384
Live free vs TMPIMAGE324 probe by -273383424 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
48160034816 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 4
- NONZERO_PHASE_DIRS_LIVE 3
- ZERO_PHASE_DIRS_LIVE 1
- NONZERO_TOTAL_BYTES_DEPTH2 25226407
- NONZERO_TOTAL_BYTES_DU 25289901
- ALL_PHASE_DU_TOTAL 25289901
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 48160034816
- DF_FREE_END 48160018432

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-324 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (1).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage325` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status228/release285/hangsynth215/health292/assets306/fuzz2/push327 + own — tmp/phase-status228 tmp/phase-release285 tmp/phase-hangsynth215 tmp/phase-health292 tmp/phase-assets306 tmp/phase-fuzz2 tmp/phase-push327 tmp/phase-tmpimage325 — 4 of 7 briefed present at snapshot scan: phase-assets306 phase-fuzz2 phase-health292 phase-status228);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING.

Derived ACTIVE live at probe: status228 audit PRESENT-root 65312 logs 2 scratch True; release285 audit ABSENT logs 0 scratch False; hangsynth215 audit PRESENT-acpi 79766 logs 5 scratch False; health292 audit ABSENT logs 7 scratch True; assets306 audit PRESENT-root 29333 logs 4 scratch True; fuzz2 audit ABSENT logs 2 scratch True; push327 audit PRESENT-root 4810 logs 9 scratch False; tmpimage325 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE324

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Phase dirs excl. own 4 -> 4 (+0; snapshot/volatility, briefed absent slots above may appear/disappear — lanes in flight at probe; no unexpected dirs).
Depth≤2 nonzero total 16807377 -> 25226407 (+8419030; nonzero dirs 2 -> 3, zero dirs 2 -> 1).
DU nonzero total 16835312 -> 25289901 (+8454589). All-phase du
total 16835312 -> 25289901 (+8454589). Zero count 2 -> 1
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (4 -> 4).
Briefed set change vs TMPIMAGE324: status228 replaces status227, release285 replaces release284, hangsynth215 unchanged, health292 replaces health291, assets306 replaces assets305, fuzz2 unchanged, push327 replaces push326, tmpimage325 replaces tmpimage324.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T14:15:01+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-assets306 | 23294 | 23294 | 2 | 2026-12-12T14:14:19+02:00 | 2026-12-12T14:14:53+02:00 | ACTIVE (briefed, nonzero <24h, 0.002h) |
| tmp/phase-fuzz2 | 25260450 | 25196956 | 9 | 2026-12-12T14:09:48+02:00 | 2026-12-12T14:15:01+02:00 | ACTIVE (briefed, nonzero <24h, 0.000h; live-growing during probe, du-depth2 63494) |
| tmp/phase-health292 | 0 | 0 | 0 | 2026-12-12T14:14:52+02:00 | 2026-12-12T14:14:52+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.003h) |
| tmp/phase-status228 | 6157 | 6157 | 1 | 2026-12-12T14:13:05+02:00 | 2026-12-12T14:13:05+02:00 | ACTIVE (briefed, nonzero <24h, 0.032h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-assets306, tmp/phase-fuzz2, tmp/phase-health292, tmp/phase-status228.
Briefed-ACTIVE absent dirs at scan: tmp/phase-release285, tmp/phase-hangsynth215, tmp/phase-push327 (excl. own).
Endprobe churn: scan 4 -> census end 4 (no added/gone at end re-check; snapshot table above is scan counts).
Not-briefed present: none.

Totals: PHASE_DIRS_EXCL_OWN 4 (NONZERO_PHASE_DIRS_LIVE 3,
ZERO_PHASE_DIRS_LIVE 1 depth≤2; briefed-ACTIVE dirs present
4 of 7 briefed slots excl. own at snapshot scan; census end 4 excl. own).
Nonzero depth≤2 total 25226407 B; nonzero `du -sb` total
25289901 B (depth≤2 != du for phase-fuzz2 live-growing this census, diff 63494).
Oldest dir is phase-fuzz2 2026-12-12T14:09:48+02:00 (0.000h old by newest);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T14:15:01+02:00. All `du -sb` rc0, no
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
reclaimable NOW 0 B. Remaining expected live only: 4 phase-* dirs present above (incl. 1 ZERO dir; briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage325.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 4, NONZERO_PHASE_DIRS_LIVE 3,
ZERO_PHASE_DIRS_LIVE 1 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 25226407,
NONZERO_TOTAL_BYTES_DU 25289901, ALL_PHASE_DU_TOTAL 25289901,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status228
tmp/phase-release285 tmp/phase-hangsynth215
tmp/phase-health292 tmp/phase-assets306
tmp/phase-fuzz2 tmp/phase-push327
tmp/phase-tmpimage325
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 25226407-16807377=8419030,
16807377-25226407=-8419030,
25289901-16835312=8454589,
4-4=0,
48160034816, 48433418240, 48160018432, 6454370304,
-273383424, 41705664512, -16384,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage325-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage325/seed-audit.md`,
  size token flipped 25226407→25226408, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage325-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage325-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage325-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage325-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage325.py`,
`logs/phase-tmpimage325-*.log`.
