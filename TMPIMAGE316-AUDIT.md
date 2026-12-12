# TMPIMAGE316 audit — `tmp/phase-*` census #316 (REPORT ONLY)
Lane TMPIMAGE316. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage316/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage316-*.log`.
Harness: `scripts/test-tmpimage316.py`.
Sources read: `TMPIMAGE315-AUDIT.md` (7 phase dirs excl. own, 3 nonzero
58504 B depth≤2 / 58504 B du, 4 zero, stale 0,
stockxbl keeper 4194304 B; trio ABSENT DELETED-BY-USER-ORDER,
conditional 0B crossings MOOT, pit file 389 B — pre-cleanup
315 snapshot after user-ordered extreme cleanup).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage316-census.log` (probe
  2026-12-12T13:47:52+02:00, cutoff 2026-12-11T13:47:52+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status222 audit PRESENT 59181 logs 7 scratch False;
release277 audit PRESENT 32366 logs 2 scratch True;
hangsynth211 audit ABSENT logs 0 scratch False;
health285 audit ABSENT logs 16 scratch True;
assets299 audit ABSENT logs 0 scratch True;
phoneready57 audit ABSENT logs 0 scratch False;
push323 audit ABSENT logs 0 scratch False;
tmpimage316 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status222 phase-release277 phase-hangsynth211 phase-health285 phase-assets299 phase-phoneready57 phase-push323 phase-tmpimage316.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-assets299, phase-health285, phase-release277 present).
Briefed-ACTIVE absent excl. own at scan: phase-status222 (audit PRESENT 59181, scratch False at probe), phase-hangsynth211, phase-phoneready57, phase-push323.
Own `phase-tmpimage316` excluded from counts.
End churn in census log: none (3 -> 3 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Disk watch: census-live DF_FREE_LIVE 49297870848 at probe
 (census log). TMPIMAGE315 probe token 17368248320.
DF_FREE_END 49297870848 at census end.
Arithmetic: 58504-2508=55996
Arithmetic: 7-3=4
Arithmetic: 3-7=-4
Arithmetic: 4-2=2
Arithmetic: 3-1=2
Arithmetic: 1366644356-1366644356=0
Arithmetic: 49297870848-17368248320=31929622528
Arithmetic: 49297870848-6454370304=42843500544
Live free vs TMPIMAGE315 probe by 31929622528 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
49297870848 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 3
- NONZERO_PHASE_DIRS_LIVE 1
- ZERO_PHASE_DIRS_LIVE 2
- NONZERO_TOTAL_BYTES_DEPTH2 2508
- NONZERO_TOTAL_BYTES_DU 2508
- ALL_PHASE_DU_TOTAL 2508
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 49297870848
- DF_FREE_END 49297870848

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-315 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage316` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status222/release277/hangsynth211/health285/assets299/phoneready57/push323 + own — tmp/phase-status222 tmp/phase-release277 tmp/phase-hangsynth211 tmp/phase-health285 tmp/phase-assets299 tmp/phase-phoneready57 tmp/phase-push323 tmp/phase-tmpimage316 — 3 of 7 briefed present at snapshot scan: phase-assets299, phase-health285, phase-release277);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING.

Derived ACTIVE live at probe: status222 audit PRESENT 59181 logs 7 scratch False; release277 audit PRESENT 32366 logs 2 scratch True; hangsynth211 audit ABSENT logs 0 scratch False; health285 audit ABSENT logs 16 scratch True; assets299 audit ABSENT logs 0 scratch True; phoneready57 audit ABSENT logs 0 scratch False; push323 audit ABSENT logs 0 scratch False; tmpimage316 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE315

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root txt/log files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
1366644356 B at TMPIMAGE314 now 0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Stray root files err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt ABSENT (census STRAYCHECK hits=[] each).
Phase dirs excl. own 7 -> 3 (-4; snapshot/volatility, briefed absent slots above).
Depth≤2 nonzero total 58504 -> 2508 (-55996; nonzero dirs 3 -> 1).
DU nonzero total 58504 -> 2508 (-55996). All-phase du
total 58504 -> 2508 (-55996). Zero count 4 -> 2
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (3 -> 3).
Briefed set change vs TMPIMAGE315: release277 replaces release276, hangsynth211 replaces hangsynth210, health285 + phoneready57 replaces shafix108 + photorec55, assets299 replaces assets298, push323 replaces push322, tmpimage316 replaces tmpimage315; status222 unchanged.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T13:47:52+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-assets299 | 2508 | 2508 | 1 | 2026-12-12T13:47:52+02:00 | 2026-12-12T13:47:52+02:00 | ACTIVE (briefed, nonzero <24h, 0.000h) |
| tmp/phase-health285 | 0 | 0 | 0 | 2026-12-12T13:47:05+02:00 | 2026-12-12T13:47:05+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.013h) |
| tmp/phase-release277 | 0 | 0 | 0 | 2026-12-12T13:46:51+02:00 | 2026-12-12T13:46:51+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.017h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-assets299, tmp/phase-health285, tmp/phase-release277.
Briefed-ACTIVE absent dirs at scan: tmp/phase-status222, tmp/phase-hangsynth211, tmp/phase-phoneready57, tmp/phase-push323 (excl. own).
Endprobe churn: scan 3 -> census end 3 (no added/gone at end re-check; snapshot table above is scan counts).

Totals: PHASE_DIRS_EXCL_OWN 3 (NONZERO_PHASE_DIRS_LIVE 1,
ZERO_PHASE_DIRS_LIVE 2 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 3 excl. own).
Nonzero depth≤2 total 2508 B; nonzero `du -sb` total
2508 B (depth≤2 == du for all live dirs this census).
Oldest dir is phase-release277 2026-12-12T13:46:51+02:00 (0.017h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T13:47:52+02:00. All `du -sb` rc0, no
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
now 0 B, crossings MOOT (2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00 no longer
govern, dirs gone). Total conditional reclaimable 0 B —
reclaimable NOW 0 B. Remaining expected live only: 3 ACTIVE
lane scratch dirs present above (briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage316.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 3, NONZERO_PHASE_DIRS_LIVE 1,
ZERO_PHASE_DIRS_LIVE 2 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 2508,
NONZERO_TOTAL_BYTES_DU 2508, ALL_PHASE_DU_TOTAL 2508,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status222
tmp/phase-release277 tmp/phase-hangsynth211
tmp/phase-health285 tmp/phase-assets299
tmp/phase-phoneready57 tmp/phase-push323
tmp/phase-tmpimage316
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 58504-2508=55996,
7-3=4,
49297870848, 17368248320, 6454370304,
31929622528, 42843500544,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage316-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage316/seed-audit.md`,
  size token flipped 2508→2509, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage316-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage316-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage316-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage316-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage316.py`,
`logs/phase-tmpimage316-*.log`.
