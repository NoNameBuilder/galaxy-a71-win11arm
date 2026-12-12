# TMPIMAGE338 audit — `tmp/phase-*` census #338 (REPORT ONLY)
Lane TMPIMAGE338. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage338/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage338-*.log`.
Harness: `scripts/test-tmpimage338.py`.
Sources read: `TMPIMAGE337-AUDIT.md` (5 dirs excl. own 215488 B,
trio ABSENT, stockxbl keeper + pit 389 B —
337 snapshot: 5 nonzero 215488 B depth≤2, 0 ZERO, stale 0).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage338-census.log` (probe
  2026-12-12T14:41:05+02:00, cutoff 2026-12-11T14:41:05+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`, acpi/ counted for hangsynth):
status233 audit ABSENT logs 2 scratch True;
release294 audit PRESENT-root 31984 logs 1 scratch True;
hangsynth221 audit ABSENT logs 0 scratch False;
health298 audit PRESENT-root 23976 logs 20 scratch False;
assets316 audit PRESENT-root 32476 logs 10 scratch False;
fuzzfix3 audit PRESENT-root 7224 logs 4 scratch False;
push333 audit ABSENT logs 2 scratch True;
tmpimage338 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status233 phase-release294 phase-hangsynth221 phase-health298 phase-assets316 phase-fuzzfix3 phase-push333 phase-tmpimage338.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-push333 phase-release294 phase-status233 present).
Briefed-ACTIVE absent excl. own at scan: phase-hangsynth221 phase-health298 phase-assets316 phase-fuzzfix3 (audits: hangsynth221 ABSENT scratch False, health298 PRESENT-root 23976 scratch False, assets316 PRESENT-root 32476 scratch False, fuzzfix3 PRESENT-root 7224 scratch False at probe).
Own `phase-tmpimage338` excluded from counts.
End churn in census log: none (3 -> 3 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Disk watch: census-live DF_FREE_LIVE 48574853120 at probe
 (census log). TMPIMAGE337 probe token 48617582592.
DF_FREE_END 48597262336 at census end.
Arithmetic: 28319-215488=-187169
Arithmetic: 215488-28319=187169
Arithmetic: 28319-988574=-960255
Arithmetic: 988574-28319=960255
Arithmetic: 3-5=-2
Arithmetic: 5-3=2
Arithmetic: 2-5=-3
Arithmetic: 5-2=3
Arithmetic: 1-0=1
Arithmetic: 0-1=-1
Arithmetic: 48574853120-48617582592=-42729472
Arithmetic: 48617582592-48574853120=42729472
Arithmetic: 48597262336-48574853120=22409216
Arithmetic: 48574853120-48597262336=-22409216
Arithmetic: 48597262336-48617582592=-20320256
Arithmetic: 48617582592-48597262336=20320256
Arithmetic: 28319-28319=0
Live free vs TMPIMAGE337 probe by -42729472 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
48574853120 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 3
- NONZERO_PHASE_DIRS_LIVE 2
- ZERO_PHASE_DIRS_LIVE 1
- NONZERO_TOTAL_BYTES_DEPTH2 28319
- NONZERO_TOTAL_BYTES_DU 28319
- ALL_PHASE_DU_TOTAL 28319
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 48574853120
- DF_FREE_END 48597262336

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-337 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (1).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage338` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status233/release294/hangsynth221/health298/assets316/fuzzfix3/push333 + own — tmp/phase-status233 tmp/phase-release294 tmp/phase-hangsynth221 tmp/phase-health298 tmp/phase-assets316 tmp/phase-fuzzfix3 tmp/phase-push333 tmp/phase-tmpimage338 — 3 of 7 briefed present at snapshot scan: phase-push333 phase-release294 phase-status233);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING. Not-briefed present at scan: none (all 3 present dirs are briefed ACTIVE).

Derived ACTIVE live at probe: status233 audit ABSENT logs 2 scratch True; release294 audit PRESENT-root 31984 logs 1 scratch True; hangsynth221 audit ABSENT logs 0 scratch False; health298 audit PRESENT-root 23976 logs 20 scratch False; assets316 audit PRESENT-root 32476 logs 10 scratch False; fuzzfix3 audit PRESENT-root 7224 logs 4 scratch False; push333 audit ABSENT logs 2 scratch True; tmpimage338 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE337

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT (no longer
govern, dirs gone). tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Phase dirs excl. own 5 -> 3 (-2; snapshot/volatility, briefed absent slots above may appear/disappear — lanes in flight at probe; hangsynth221/health298/assets316/fuzzfix3 absent at scan, no unexpected stale dirs; no not-briefed dirs present at scan).
Depth≤2 nonzero total 215488 -> 28319 (-187169; nonzero dirs 5 -> 2, zero dirs 0 -> 1).
DU nonzero total 988574 -> 28319 (-960255). All-phase du
total 988574 -> 28319 (-960255). Zero count 0 -> 1
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (3 -> 3).
Briefed set change vs TMPIMAGE337: status233 replaces status232, release294 unchanged, hangsynth221 replaces hangsynth220, health298 unchanged, assets316 unchanged, fuzzfix3 unchanged, push333 unchanged, tmpimage338 replaces tmpimage337; no not-briefed dirs present at scan.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T14:41:05+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-push333 | 23639 | 23639 | 5 | 2026-12-12T14:40:21+02:00 | 2026-12-12T14:40:21+02:00 | ACTIVE (briefed, nonzero <24h, 0.012h) |
| tmp/phase-release294 | 0 | 0 | 0 | 2026-12-12T14:40:55+02:00 | 2026-12-12T14:40:55+02:00 | ACTIVE/ZERO (briefed, zero <24h, 0.003h) |
| tmp/phase-status233 | 4680 | 4680 | 1 | 2026-12-12T14:40:44+02:00 | 2026-12-12T14:40:44+02:00 | ACTIVE (briefed, nonzero <24h, 0.006h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-push333, tmp/phase-release294, tmp/phase-status233.
Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth221, tmp/phase-health298, tmp/phase-assets316, tmp/phase-fuzzfix3 (excl. own).
Endprobe churn: scan 3 -> census end 3 (no added/gone at end re-check; snapshot table above is scan counts).
Not-briefed present: none.

Totals: PHASE_DIRS_EXCL_OWN 3 (NONZERO_PHASE_DIRS_LIVE 2,
ZERO_PHASE_DIRS_LIVE 1 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 3 excl. own).
Nonzero depth≤2 total 28319 B; nonzero `du -sb` total
28319 B (depth≤2 equals du for all present dirs this lane).
Oldest dir is phase-push333 2026-12-12T14:40:21+02:00 (by dir mtime);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T14:41:05+02:00. All `du -sb` rc0, no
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
every live phase-* dir is briefed ACTIVE, or briefed ACTIVE by dir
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
reclaimable NOW 0 B. Remaining expected live only: 3 phase-* dirs present above (incl. 1 ZERO dir; briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage338.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 3, NONZERO_PHASE_DIRS_LIVE 2,
ZERO_PHASE_DIRS_LIVE 1 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 28319,
NONZERO_TOTAL_BYTES_DU 28319, ALL_PHASE_DU_TOTAL 28319,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status233
tmp/phase-release294
tmp/phase-hangsynth221
tmp/phase-health298 tmp/phase-assets316
tmp/phase-fuzzfix3 tmp/phase-push333
tmp/phase-tmpimage338
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 28319-215488=-187169,
215488-28319=187169,
28319-988574=-960255,
988574-28319=960255,
3-5=-2,
5-3=2,
2-5=-3,
5-2=3,
1-0=1,
0-1=-1,
48574853120-48617582592=-42729472,
48617582592-48574853120=42729472,
48597262336-48574853120=22409216,
48574853120-48597262336=-22409216,
28319-28319=0,
48574853120, 48617582592, 48597262336,
-42729472, 42729472, 22409216, -22409216,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage338-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage338/seed-audit.md`,
  size token flipped 28319→28320, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage338-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage338-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage338-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage338-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage338.py`,
`logs/phase-tmpimage338-*.log`.
