# TMPIMAGE319 audit — `tmp/phase-*` census #319 (REPORT ONLY)
Lane TMPIMAGE319. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage319/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage319-*.log`.
Harness: `scripts/test-tmpimage319.py`.
Sources read: `TMPIMAGE318-AUDIT.md` (2 phase dirs excl. own, 2 nonzero
29724 B depth≤2 / 29724 B du, 0 zero, stale 0,
stockxbl keeper 4194304 B; trio ABSENT DELETED-BY-USER-ORDER,
conditional 0B crossings MOOT, pit file 389 B — pre-cleanup
318 snapshot after user-ordered extreme cleanup).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage319-census.log` (probe
  2026-12-12T13:56:10+02:00, cutoff 2026-12-11T13:56:10+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status223 audit PRESENT 61671 logs 6 scratch False;
release279 audit PRESENT 32322 logs 5 scratch False;
hangsynth212 audit ABSENT logs 1 scratch True;
health287 audit ABSENT logs 18 scratch True;
assets301 audit ABSENT logs 1 scratch True;
fuzz1 audit ABSENT logs 1 scratch True;
push324 audit ABSENT logs 0 scratch True;
tmpimage319 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status223 phase-release279 phase-hangsynth212 phase-health287 phase-assets301 phase-fuzz1 phase-push324 phase-tmpimage319.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
5 of 7 briefed slots excl. own (phase-assets301, phase-fuzz1, phase-hangsynth212, phase-health287, phase-push324 present).
Briefed-ACTIVE absent excl. own at scan: phase-status223 (audit PRESENT 61671, scratch False at probe), phase-release279 (audit PRESENT 32322, scratch False at probe).
Own `phase-tmpimage319` excluded from counts.
End churn in census log: none (5 -> 5 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Disk watch: census-live DF_FREE_LIVE 49178812416 at probe
 (census log). TMPIMAGE318 probe token 49162252288.
DF_FREE_END 49178591232 at census end.
Arithmetic: 23418-29724=-6306
Arithmetic: 29724-23418=6306
Arithmetic: 5-2=3
Arithmetic: 49178812416-49162252288=16560128
Arithmetic: 49178812416-6454370304=42714447112
Arithmetic: 49178591232-49178812416=-221184
Live free vs TMPIMAGE318 probe by 16560128 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
49178812416 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 5
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 1
- NONZERO_TOTAL_BYTES_DEPTH2 23418
- NONZERO_TOTAL_BYTES_DU 23418
- ALL_PHASE_DU_TOTAL 23418
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 49178812416
- DF_FREE_END 49178591232

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-318 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (1).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage319` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status223/release279/hangsynth212/health287/assets301/fuzz1/push324 + own — tmp/phase-status223 tmp/phase-release279 tmp/phase-hangsynth212 tmp/phase-health287 tmp/phase-assets301 tmp/phase-fuzz1 tmp/phase-push324 tmp/phase-tmpimage319 — 5 of 7 briefed present at snapshot scan: phase-assets301, phase-fuzz1, phase-hangsynth212, phase-health287, phase-push324);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING.

Derived ACTIVE live at probe: status223 audit PRESENT 61671 logs 6 scratch False; release279 audit PRESENT 32322 logs 5 scratch False; hangsynth212 audit ABSENT logs 1 scratch True; health287 audit ABSENT logs 18 scratch True; assets301 audit ABSENT logs 1 scratch True; fuzz1 audit ABSENT logs 1 scratch True; push324 audit ABSENT logs 0 scratch True; tmpimage319 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE318

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Stray root files err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt ABSENT (census STRAYCHECK hits=[] each).
Phase dirs excl. own 2 -> 5 (+3; snapshot/volatility, briefed absent slots above).
Depth≤2 nonzero total 29724 -> 23418 (-6306; nonzero dirs 2 -> 4).
DU nonzero total 29724 -> 23418 (-6306). All-phase du
total 29724 -> 23418 (-6306). Zero count 0 -> 1
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (5 -> 5).
Briefed set change vs TMPIMAGE318: release279 replaces release278, health287 replaces health286, assets301 replaces assets300, push324 replaces push323, status223+hangsynth212+fuzz1 unchanged, tmpimage319 replaces tmpimage318.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T13:56:10+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-assets301 | 2317 | 2317 | 1 | 2026-12-12T13:56:08+02:00 | 2026-12-12T13:56:08+02:00 | ACTIVE (briefed, nonzero <24h, 0.000h) |
| tmp/phase-fuzz1 | 16491 | 16491 | 4 | 2026-12-12T13:55:53+02:00 | 2026-12-12T13:56:10+02:00 | ACTIVE (briefed, nonzero <24h, -0.000h) |
| tmp/phase-hangsynth212 | 0 | 0 | 0 | 2026-12-12T13:54:06+02:00 | 2026-12-12T13:54:06+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.035h) |
| tmp/phase-health287 | 2569 | 2569 | 1 | 2026-12-12T13:55:55+02:00 | 2026-12-12T13:55:55+02:00 | ACTIVE (briefed, nonzero <24h, 0.004h) |
| tmp/phase-push324 | 2041 | 2041 | 1 | 2026-12-12T13:56:09+02:00 | 2026-12-12T13:56:09+02:00 | ACTIVE (briefed, nonzero <24h, 0.000h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-assets301, tmp/phase-fuzz1, tmp/phase-hangsynth212, tmp/phase-health287, tmp/phase-push324.
Briefed-ACTIVE absent dirs at scan: tmp/phase-status223, tmp/phase-release279 (excl. own).
Endprobe churn: scan 5 -> census end 5 (no added/gone at end re-check; snapshot table above is scan counts).

Totals: PHASE_DIRS_EXCL_OWN 5 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 1 depth≤2; briefed-ACTIVE dirs present
5 of 7 briefed slots excl. own at snapshot scan; census end 5 excl. own).
Nonzero depth≤2 total 23418 B; nonzero `du -sb` total
23418 B (depth≤2 == du for all live dirs this census).
Oldest dir is phase-hangsynth212 2026-12-12T13:54:06+02:00 (0.035h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T13:56:10+02:00. All `du -sb` rc0, no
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
reclaimable NOW 0 B. Remaining expected live only: 5 ACTIVE
lane scratch dirs present above (briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage319.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 5, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 1 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 23418,
NONZERO_TOTAL_BYTES_DU 23418, ALL_PHASE_DU_TOTAL 23418,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status223
tmp/phase-release279 tmp/phase-hangsynth212
tmp/phase-health287 tmp/phase-assets301
tmp/phase-fuzz1 tmp/phase-push324
tmp/phase-tmpimage319
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 23418-29724=-6306,
29724-23418=6306,
5-2=3,
49178812416, 49162252288, 49178591232, 6454370304,
16560128, 42714447112,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage319-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage319/seed-audit.md`,
  size token flipped 23418→23419, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage319-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage319-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage319-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage319-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage319.py`,
`logs/phase-tmpimage319-*.log`.
