# TMPIMAGE320 audit — `tmp/phase-*` census #320 (REPORT ONLY)
Lane TMPIMAGE320. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage320/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage320-*.log`.
Harness: `scripts/test-tmpimage320.py`.
Sources read: `TMPIMAGE319-AUDIT.md` (5 phase dirs excl. own, 4 nonzero
23418 B depth≤2 / 23418 B du, 1 zero, stale 0,
stockxbl keeper 4194304 B; trio ABSENT DELETED-BY-USER-ORDER,
conditional 0B crossings MOOT, pit file 389 B — pre-cleanup
319 snapshot after user-ordered extreme cleanup).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage320-census.log` (probe
  2026-12-12T13:57:25+02:00, cutoff 2026-12-11T13:57:25+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status224 audit ABSENT logs 0 scratch True;
release280 audit PRESENT 32462 logs 0 scratch False;
hangsynth212 audit ABSENT logs 3 scratch False;
health287 audit PRESENT 18483 logs 20 scratch False;
assets301 audit PRESENT 28241 logs 4 scratch True;
fuzz1 audit PRESENT 13895 logs 3 scratch True;
push324 audit ABSENT logs 0 scratch True;
tmpimage320 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status224 phase-release280 phase-hangsynth212 phase-health287 phase-assets301 phase-fuzz1 phase-push324 phase-tmpimage320.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed slots excl. own (phase-assets301, phase-fuzz1, phase-push324, phase-status224 present).
Briefed-ACTIVE absent excl. own at scan: phase-release280 (audit PRESENT 32462, scratch False at probe), phase-hangsynth212 (audit ABSENT logs 3, scratch False at probe), phase-health287 (audit PRESENT 18483, scratch False at probe).
Own `phase-tmpimage320` excluded from counts.
End churn in census log: none (4 -> 4 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Disk watch: census-live DF_FREE_LIVE 49161068544 at probe
 (census log). TMPIMAGE319 probe token 49178812416.
DF_FREE_END 49160908800 at census end.
Arithmetic: 68240-23418=44822
Arithmetic: 23418-68240=-44822
Arithmetic: 4-5=-1
Arithmetic: 49161068544-49178812416=-17743872
Arithmetic: 49161068544-6454370304=42706698240
Arithmetic: 49160908800-49161068544=-159744
Live free vs TMPIMAGE319 probe by -17743872 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
49161068544 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 4
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 0
- NONZERO_TOTAL_BYTES_DEPTH2 68240
- NONZERO_TOTAL_BYTES_DU 68240
- ALL_PHASE_DU_TOTAL 68240
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 49161068544
- DF_FREE_END 49160908800

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-319 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (0).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage320` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status224/release280/hangsynth212/health287/assets301/fuzz1/push324 + own — tmp/phase-status224 tmp/phase-release280 tmp/phase-hangsynth212 tmp/phase-health287 tmp/phase-assets301 tmp/phase-fuzz1 tmp/phase-push324 tmp/phase-tmpimage320 — 4 of 7 briefed present at snapshot scan: phase-assets301, phase-fuzz1, phase-push324, phase-status224);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING.

Derived ACTIVE live at probe: status224 audit ABSENT logs 0 scratch True; release280 audit PRESENT 32462 logs 0 scratch False; hangsynth212 audit ABSENT logs 3 scratch False; health287 audit PRESENT 18483 logs 20 scratch False; assets301 audit PRESENT 28241 logs 4 scratch True; fuzz1 audit PRESENT 13895 logs 3 scratch True; push324 audit ABSENT logs 0 scratch True; tmpimage320 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE319

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Stray root files err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt ABSENT (census STRAYCHECK hits=[] each).
Phase dirs excl. own 5 -> 4 (-1; snapshot/volatility, briefed absent slots above).
Depth≤2 nonzero total 23418 -> 68240 (+44822; nonzero dirs 4 -> 4).
DU nonzero total 23418 -> 68240 (+44822). All-phase du
total 23418 -> 68240 (+44822). Zero count 1 -> 0
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (4 -> 4).
Briefed set change vs TMPIMAGE319: status224 replaces status223, release280 replaces release279, hangsynth212+health287+assets301+fuzz1+push324 unchanged, tmpimage320 replaces tmpimage319.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T13:57:25+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-assets301 | 18761 | 18761 | 2 | 2026-12-12T13:57:11+02:00 | 2026-12-12T13:57:11+02:00 | ACTIVE (briefed, nonzero <24h, 0.004h) |
| tmp/phase-fuzz1 | 30407 | 30407 | 6 | 2026-12-12T13:57:13+02:00 | 2026-12-12T13:57:23+02:00 | ACTIVE (briefed, nonzero <24h, 0.001h) |
| tmp/phase-push324 | 13215 | 13215 | 2 | 2026-12-12T13:56:36+02:00 | 2026-12-12T13:57:25+02:00 | ACTIVE (briefed, nonzero <24h, 0.000h) |
| tmp/phase-status224 | 5857 | 5857 | 1 | 2026-12-12T13:57:08+02:00 | 2026-12-12T13:57:08+02:00 | ACTIVE (briefed, nonzero <24h, 0.005h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-assets301, tmp/phase-fuzz1, tmp/phase-push324, tmp/phase-status224.
Briefed-ACTIVE absent dirs at scan: tmp/phase-release280, tmp/phase-hangsynth212, tmp/phase-health287 (excl. own).
Endprobe churn: scan 4 -> census end 4 (no added/gone at end re-check; snapshot table above is scan counts).

Totals: PHASE_DIRS_EXCL_OWN 4 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 0 depth≤2; briefed-ACTIVE dirs present
4 of 7 briefed slots excl. own at snapshot scan; census end 4 excl. own).
Nonzero depth≤2 total 68240 B; nonzero `du -sb` total
68240 B (depth≤2 == du for all live dirs this census).
Oldest dir is phase-push324 2026-12-12T13:56:36+02:00 (0.014h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T13:57:25+02:00. All `du -sb` rc0, no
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
every live phase-* dir is briefed ACTIVE and <24h old by dir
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
reclaimable NOW 0 B. Remaining expected live only: 4 ACTIVE
lane scratch dirs present above (briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage320.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 4, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 0 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 68240,
NONZERO_TOTAL_BYTES_DU 68240, ALL_PHASE_DU_TOTAL 68240,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status224
tmp/phase-release280 tmp/phase-hangsynth212
tmp/phase-health287 tmp/phase-assets301
tmp/phase-fuzz1 tmp/phase-push324
tmp/phase-tmpimage320
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 68240-23418=44822,
23418-68240=-44822,
4-5=-1,
49161068544, 49178812416, 49160908800, 6454370304,
-17743872, 42706698240,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage320-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage320/seed-audit.md`,
  size token flipped 68240→68241, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage320-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage320-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage320-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage320-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage320.py`,
`logs/phase-tmpimage320-*.log`.
