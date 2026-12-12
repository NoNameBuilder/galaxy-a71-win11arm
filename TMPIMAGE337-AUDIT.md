# TMPIMAGE337 audit — `tmp/phase-*` census #337 (REPORT ONLY)
Lane TMPIMAGE337. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage337/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage337-*.log`.
Harness: `scripts/test-tmpimage337.py`.
Sources read: `TMPIMAGE336-AUDIT.md` (6 dirs excl. own 90435 B,
trio ABSENT, stockxbl keeper + pit 389 B —
336 snapshot: 4 nonzero 90435 B depth≤2, 2 ZERO, stale 0).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage337-census.log` (probe
  2026-12-12T14:39:53+02:00, cutoff 2026-12-11T14:39:53+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`, acpi/ counted for hangsynth220):
status232 audit PRESENT-root 53336 logs 6 scratch False;
release294 audit ABSENT logs 0 scratch False;
hangsynth220 audit PRESENT-acpi 132562 logs 1 scratch True;
health298 audit PRESENT-root 23932 logs 17 scratch True;
assets316 audit ABSENT logs 4 scratch True;
fuzzfix3 audit ABSENT logs 3 scratch True;
push333 audit ABSENT logs 0 scratch True;
tmpimage337 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status232 phase-release294 phase-hangsynth220 phase-health298 phase-assets316 phase-fuzzfix3 phase-push333 phase-tmpimage337.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
5 of 7 briefed slots excl. own (phase-assets316 phase-fuzzfix3 phase-hangsynth220 phase-health298 phase-push333 present).
Briefed-ACTIVE absent excl. own at scan: phase-status232 phase-release294 (audits: status232 PRESENT-root 53336 scratch False, release294 ABSENT scratch False at probe).
Own `phase-tmpimage337` excluded from counts.
End churn in census log: none (5 -> 5 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Disk watch: census-live DF_FREE_LIVE 48617582592 at probe
 (census log). TMPIMAGE336 probe token 48679030784.
DF_FREE_END 48622956544 at census end.
Arithmetic: 215488-90435=125053
Arithmetic: 90435-215488=-125053
Arithmetic: 988574-604440=384134
Arithmetic: 604440-988574=-384134
Arithmetic: 5-6=-1
Arithmetic: 6-5=1
Arithmetic: 5-4=1
Arithmetic: 4-5=-1
Arithmetic: 0-2=-2
Arithmetic: 2-0=2
Arithmetic: 48617582592-48679030784=-61448192
Arithmetic: 48679030784-48617582592=61448192
Arithmetic: 48617582592-48622956544=-5373952
Arithmetic: 48622956544-48617582592=5373952
Arithmetic: 215488-215488=0
Live free vs TMPIMAGE336 probe by -61448192 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
48617582592 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 5
- NONZERO_PHASE_DIRS_LIVE 5
- ZERO_PHASE_DIRS_LIVE 0
- NONZERO_TOTAL_BYTES_DEPTH2 215488
- NONZERO_TOTAL_BYTES_DU 988574
- ALL_PHASE_DU_TOTAL 988574
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 48617582592
- DF_FREE_END 48622956544

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-336 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (0).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage337` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status232/release294/hangsynth220/health298/assets316/fuzzfix3/push333 + own — tmp/phase-status232 tmp/phase-release294 tmp/phase-hangsynth220 tmp/phase-health298 tmp/phase-assets316 tmp/phase-fuzzfix3 tmp/phase-push333 tmp/phase-tmpimage337 — 5 of 7 briefed present at snapshot scan: phase-assets316 phase-fuzzfix3 phase-hangsynth220 phase-health298 phase-push333);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING. Not-briefed present at scan: none (all 5 present dirs are briefed ACTIVE).

Derived ACTIVE live at probe: status232 audit PRESENT-root 53336 logs 6 scratch False; release294 audit ABSENT logs 0 scratch False; hangsynth220 audit PRESENT-acpi 132562 logs 1 scratch True; health298 audit PRESENT-root 23932 logs 17 scratch True; assets316 audit ABSENT logs 4 scratch True; fuzzfix3 audit ABSENT logs 3 scratch True; push333 audit ABSENT logs 0 scratch True; tmpimage337 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE336

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT (no longer
govern, dirs gone). tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Phase dirs excl. own 6 -> 5 (-1; snapshot/volatility, briefed absent slots above may appear/disappear — lanes in flight at probe; status232/release294 absent at scan, no unexpected stale dirs; no not-briefed dirs present at scan).
Depth≤2 nonzero total 90435 -> 215488 (+125053; nonzero dirs 4 -> 5, zero dirs 2 -> 0).
DU nonzero total 604440 -> 988574 (+384134). All-phase du
total 604440 -> 988574 (+384134). Zero count 2 -> 0
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (5 -> 5).
Briefed set change vs TMPIMAGE336: status232 unchanged, release294 replaces release293, hangsynth220 unchanged, health298 replaces health297, assets316 replaces assets315, fuzzfix3 unchanged, push333 unchanged, tmpimage337 replaces tmpimage336; no not-briefed dirs present at scan.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T14:39:53+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-assets316 | 2833 | 2833 | 1 | 2026-12-12T14:39:10+02:00 | 2026-12-12T14:39:10+02:00 | ACTIVE (briefed, nonzero <24h, 0.012h) |
| tmp/phase-fuzzfix3 | 908220 | 135134 | 17 | 2026-12-12T14:39:09+02:00 | 2026-12-12T14:39:36+02:00 | ACTIVE (briefed, nonzero <24h, 0.004h) |
| tmp/phase-hangsynth220 | 55747 | 55747 | 1 | 2026-12-12T14:39:28+02:00 | 2026-12-12T14:39:28+02:00 | ACTIVE (briefed, nonzero <24h, 0.007h) |
| tmp/phase-health298 | 3022 | 3022 | 2 | 2026-12-12T14:39:38+02:00 | 2026-12-12T14:39:38+02:00 | ACTIVE (briefed, nonzero <24h, 0.004h) |
| tmp/phase-push333 | 18752 | 18752 | 4 | 2026-12-12T14:39:26+02:00 | 2026-12-12T14:39:26+02:00 | ACTIVE (briefed, nonzero <24h, 0.007h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-assets316, tmp/phase-fuzzfix3, tmp/phase-hangsynth220, tmp/phase-health298, tmp/phase-push333.
Briefed-ACTIVE absent dirs at scan: tmp/phase-status232, tmp/phase-release294 (excl. own).
Endprobe churn: scan 5 -> census end 5 (no added/gone at end re-check; snapshot table above is scan counts).
Not-briefed present: none.

Totals: PHASE_DIRS_EXCL_OWN 5 (NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 0 depth≤2; briefed-ACTIVE dirs present
5 of 7 briefed slots excl. own at snapshot scan; census end 5 excl. own).
Nonzero depth≤2 total 215488 B; nonzero `du -sb` total
988574 B (depth≤2 differs from du: phase-fuzzfix3 908220 du vs 135134 depth≤2, below-depth2 bytes 773086).
Oldest dir is phase-fuzzfix3 2026-12-12T14:39:09+02:00 (by dir mtime);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T14:39:53+02:00. All `du -sb` rc0, no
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
reclaimable NOW 0 B. Remaining expected live only: 5 phase-* dirs present above (incl. 0 ZERO dirs; briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage337.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 5, NONZERO_PHASE_DIRS_LIVE 5,
ZERO_PHASE_DIRS_LIVE 0 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 215488,
NONZERO_TOTAL_BYTES_DU 988574, ALL_PHASE_DU_TOTAL 988574,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status232
tmp/phase-release294
tmp/phase-hangsynth220
tmp/phase-health298 tmp/phase-assets316
tmp/phase-fuzzfix3 tmp/phase-push333
tmp/phase-tmpimage337
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 215488-90435=125053,
90435-215488=-125053,
988574-604440=384134,
604440-988574=-384134,
5-6=-1,
6-5=1,
5-4=1,
4-5=-1,
0-2=-2,
2-0=2,
48617582592-48679030784=-61448192,
48679030784-48617582592=61448192,
48617582592-48622956544=-5373952,
48622956544-48617582592=5373952,
48617582592, 48679030784, 48622956544,
-61448192, 61448192, -5373952,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage337-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage337/seed-audit.md`,
  size token flipped 215488→215489, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage337-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage337-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage337-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage337-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage337.py`,
`logs/phase-tmpimage337-*.log`.
