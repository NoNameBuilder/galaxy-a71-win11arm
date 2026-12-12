# TMPIMAGE335 audit — `tmp/phase-*` census #335 (REPORT ONLY)
Lane TMPIMAGE335. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage335/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage335-*.log`.
Harness: `scripts/test-tmpimage335.py`.
Sources read: `TMPIMAGE334-AUDIT.md` (4 dirs excl. own 80019 B,
trio ABSENT, stockxbl keeper + pit 389 B —
334 snapshot: 3 nonzero 80019 B depth≤2, 1 ZERO, stale 0).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage335-census.log` (probe
  2026-12-12T14:37:26+02:00, cutoff 2026-12-11T14:37:26+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`, acpi/ counted for hangsynth219):
status232 audit ABSENT logs 1 scratch True;
release292 audit PRESENT-root 32365 logs 5 scratch False;
hangsynth219 audit PRESENT-acpi 111464 logs 2 scratch True;
health297 audit ABSENT logs 17 scratch True;
assets314 audit ABSENT logs 4 scratch True;
fuzzfix3 audit ABSENT logs 0 scratch True;
push333 audit ABSENT logs 0 scratch True;
tmpimage335 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-assets314 phase-fuzzfix3 phase-hangsynth219 phase-health297 phase-push333 phase-release292 phase-status232 phase-tmpimage335.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
6 of 7 briefed slots excl. own (phase-assets314 phase-fuzzfix3 phase-hangsynth219 phase-health297 phase-push333 phase-status232 present).
Briefed-ACTIVE absent excl. own at scan: phase-release292 (audit PRESENT-root 32365, scratch False at probe).
Own `phase-tmpimage335` excluded from counts.
End churn in census log: none (6 -> 6 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Disk watch: census-live DF_FREE_LIVE 48703234048 at probe
 (census log). TMPIMAGE334 probe token 48703946752.
DF_FREE_END 48703234048 at census end.
Arithmetic: 73772-80019=-6247
Arithmetic: 80019-73772=6247
Arithmetic: 73772-6419364=-6345592
Arithmetic: 6419364-73772=6345592
Arithmetic: 6-4=2
Arithmetic: 4-6=-2
Arithmetic: 5-3=2
Arithmetic: 3-5=-2
Arithmetic: 1-1=0
Arithmetic: 48703234048-48703946752=-712704
Arithmetic: 48703946752-48703234048=712704
Arithmetic: 48703234048-48692748288=10485760
Arithmetic: 48692748288-48703234048=-10485760
Arithmetic: 48703234048-48715964416=-12730368
Arithmetic: 48715964416-48703234048=12730368
Arithmetic: 73772-73772=0
Live free vs TMPIMAGE334 probe by -712704 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
48703234048 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 6
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 1
- NONZERO_TOTAL_BYTES_DEPTH2 73772
- NONZERO_TOTAL_BYTES_DU 73772
- ALL_PHASE_DU_TOTAL 73772
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 48703234048
- DF_FREE_END 48703234048

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-334 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (1).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage335` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status232/release292/hangsynth219/health297/assets314/fuzzfix3/push333 + own — tmp/phase-status232 tmp/phase-release292 tmp/phase-hangsynth219 tmp/phase-health297 tmp/phase-assets314 tmp/phase-fuzzfix3 tmp/phase-push333 tmp/phase-tmpimage335 — 6 of 7 briefed present at snapshot scan: phase-assets314 phase-fuzzfix3 phase-hangsynth219 phase-health297 phase-push333 phase-status232);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING. Not-briefed present at scan: none (all 6 present dirs are briefed ACTIVE; phase-health297 ZERO briefed ACTIVE <24h).

Derived ACTIVE live at probe: status232 audit ABSENT logs 1 scratch True; release292 audit PRESENT-root 32365 logs 5 scratch False; hangsynth219 audit PRESENT-acpi 111464 logs 2 scratch True; health297 audit ABSENT logs 17 scratch True; assets314 audit ABSENT logs 4 scratch True; fuzzfix3 audit ABSENT logs 0 scratch True; push333 audit ABSENT logs 0 scratch True; tmpimage335 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE334

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Phase dirs excl. own 4 -> 6 (+2; snapshot/volatility, briefed absent slots above may appear/disappear — lanes in flight at probe; release292 absent at scan, no unexpected stale dirs; no not-briefed dirs present at scan).
Depth≤2 nonzero total 80019 -> 73772 (-6247; nonzero dirs 3 -> 5, zero dirs 1 -> 1).
DU nonzero total 6419364 -> 73772 (-6345592). All-phase du
total 6419364 -> 73772 (-6345592). Zero count 1 -> 1
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (6 -> 6).
Briefed set change vs TMPIMAGE334: status232 replaces status231, release292 unchanged, hangsynth219 unchanged, health297 replaces health296, assets314 replaces assets313, fuzzfix3 replaces fuzz3, push333 replaces push332, tmpimage335 replaces tmpimage334; no not-briefed dirs present at scan.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T14:37:26+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-assets314 | 2920 | 2920 | 1 | 2026-12-12T14:36:47+02:00 | 2026-12-12T14:36:47+02:00 | ACTIVE (briefed, nonzero <24h, 0.011h) |
| tmp/phase-fuzzfix3 | 8566 | 8566 | 2 | 2026-12-12T14:37:23+02:00 | 2026-12-12T14:37:23+02:00 | ACTIVE (briefed, nonzero <24h, 0.001h) |
| tmp/phase-hangsynth219 | 49143 | 49143 | 1 | 2026-12-12T14:36:22+02:00 | 2026-12-12T14:37:06+02:00 | ACTIVE (briefed, nonzero <24h, 0.005h) |
| tmp/phase-health297 | 0 | 0 | 0 | 2026-12-12T14:37:02+02:00 | 2026-12-12T14:37:02+02:00 | ZERO ACTIVE (briefed, depth≤2 size 0, 0.006h) |
| tmp/phase-push333 | 8871 | 8871 | 1 | 2026-12-12T14:36:40+02:00 | 2026-12-12T14:36:40+02:00 | ACTIVE (briefed, nonzero <24h, 0.013h) |
| tmp/phase-status232 | 4272 | 4272 | 1 | 2026-12-12T14:36:56+02:00 | 2026-12-12T14:36:56+02:00 | ACTIVE (briefed, nonzero <24h, 0.008h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-assets314, tmp/phase-fuzzfix3, tmp/phase-hangsynth219, tmp/phase-health297, tmp/phase-push333, tmp/phase-status232.
Briefed-ACTIVE absent dirs at scan: tmp/phase-release292 (excl. own).
Endprobe churn: scan 6 -> census end 6 (no added/gone at end re-check; snapshot table above is scan counts).
Not-briefed present: none.

Totals: PHASE_DIRS_EXCL_OWN 6 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 1 depth≤2; briefed-ACTIVE dirs present
6 of 7 briefed slots excl. own at snapshot scan; census end 6 excl. own).
Nonzero depth≤2 total 73772 B; nonzero `du -sb` total
73772 B (depth≤2 differs from du: none this probe, below-depth2 bytes 0).
Oldest dir is phase-hangsynth219 2026-12-12T14:36:22+02:00 (by dir mtime);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T14:37:26+02:00. All `du -sb` rc0, no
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
reclaimable NOW 0 B. Remaining expected live only: 6 phase-* dirs present above (incl. 1 ZERO dir; briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage335.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 6, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 1 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 73772,
NONZERO_TOTAL_BYTES_DU 73772, ALL_PHASE_DU_TOTAL 73772,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status232
tmp/phase-release292
tmp/phase-hangsynth219
tmp/phase-health297 tmp/phase-assets314
tmp/phase-fuzzfix3 tmp/phase-push333
tmp/phase-tmpimage335
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 73772-80019=-6247,
80019-73772=6247,
73772-6419364=-6345592,
6419364-73772=6345592,
6-4=2,
4-6=-2,
5-3=2,
3-5=-2,
1-1=0,
48703234048, 48703946752, 48692748288,
-712704, 712704, 10485760,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage335-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage335/seed-audit.md`,
  size token flipped 73772→73773, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage335-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage335-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage335-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage335-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage335.py`,
`logs/phase-tmpimage335-*.log`.
