# TMPIMAGE339 audit — `tmp/phase-*` census #339 (REPORT ONLY)
Lane TMPIMAGE339. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage339/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage339-*.log`.
Harness: `scripts/test-tmpimage339.py`.
Sources read: `TMPIMAGE338-AUDIT.md` (3 dirs excl. own 28319 B,
trio ABSENT, stockxbl keeper + pit 389 B —
338 snapshot: 2 nonzero 28319 B depth≤2, 1 ZERO, stale 0).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage339-census.log` (probe
  2026-12-12T14:42:58+02:00, cutoff 2026-12-11T14:42:58+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`, acpi/ counted for hangsynth):
status233 audit PRESENT-root 53160 logs 6 scratch False;
release295 audit PRESENT-root 31844 logs 3 scratch False;
hangsynth221 audit ABSENT logs 0 scratch True;
health299 audit ABSENT logs 1 scratch True;
assets317 audit PRESENT-root 35217 logs 7 scratch False;
fuzz4 audit ABSENT logs 0 scratch True;
push334 audit ABSENT logs 1 scratch True;
tmpimage339 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status233 phase-release295 phase-hangsynth221 phase-health299 phase-assets317 phase-fuzz4 phase-push334 phase-tmpimage339.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed slots excl. own (phase-fuzz4 phase-hangsynth221 phase-health299 phase-push334 present).
Briefed-ACTIVE absent excl. own at scan: phase-status233 phase-release295 phase-assets317 (audits: status233 PRESENT-root 53160 scratch False, release295 PRESENT-root 31844 scratch False, assets317 PRESENT-root 35217 scratch False at probe).
Own `phase-tmpimage339` excluded from counts.
End churn in census log: none (4 -> 4 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Disk watch: census-live DF_FREE_LIVE 48397656064 at probe
 (census log). TMPIMAGE338 probe token 48574853120.
DF_FREE_END 48408055808 at census end.
Arithmetic: 126486-28319=98167
Arithmetic: 28319-126486=-98167
Arithmetic: 324538603-28319=324510284
Arithmetic: 28319-324538603=-324510284
Arithmetic: 4-3=1
Arithmetic: 3-4=-1
Arithmetic: 2-2=0
Arithmetic: 2-1=1
Arithmetic: 1-2=-1
Arithmetic: 48397656064-48574853120=-177197056
Arithmetic: 48574853120-48397656064=177197056
Arithmetic: 48408055808-48397656064=10399744
Arithmetic: 48397656064-48408055808=-10399744
Arithmetic: 48408055808-48574853120=-166797312
Arithmetic: 48574853120-48408055808=166797312
Arithmetic: 48408055808-48597262336=-189206528
Arithmetic: 48597262336-48408055808=189206528
Arithmetic: 126486-126486=0
Live free vs TMPIMAGE338 probe by -177197056 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
48397656064 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 4
- NONZERO_PHASE_DIRS_LIVE 2
- ZERO_PHASE_DIRS_LIVE 2
- NONZERO_TOTAL_BYTES_DEPTH2 126486
- NONZERO_TOTAL_BYTES_DU 324538603
- ALL_PHASE_DU_TOTAL 324538603
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 48397656064
- DF_FREE_END 48408055808

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-338 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage339` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status233/release295/hangsynth221/health299/assets317/fuzz4/push334 + own — tmp/phase-status233 tmp/phase-release295 tmp/phase-hangsynth221 tmp/phase-health299 tmp/phase-assets317 tmp/phase-fuzz4 tmp/phase-push334 tmp/phase-tmpimage339 — 4 of 7 briefed present at snapshot scan: phase-fuzz4 phase-hangsynth221 phase-health299 phase-push334);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING. Not-briefed present at scan: none (all 4 present dirs are briefed ACTIVE).

Derived ACTIVE live at probe: status233 audit PRESENT-root 53160 logs 6 scratch False; release295 audit PRESENT-root 31844 logs 3 scratch False; hangsynth221 audit ABSENT logs 0 scratch True; health299 audit ABSENT logs 1 scratch True; assets317 audit PRESENT-root 35217 logs 7 scratch False; fuzz4 audit ABSENT logs 0 scratch True; push334 audit ABSENT logs 1 scratch True; tmpimage339 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE338

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT (no longer
govern, dirs gone). tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Phase dirs excl. own 3 -> 4 (+1; snapshot/volatility, briefed absent slots above may appear/disappear — lanes in flight at probe; status233/release295/assets317 absent at scan, no unexpected stale dirs; no not-briefed dirs present at scan).
Depth≤2 nonzero total 28319 -> 126486 (+98167; nonzero dirs 2 -> 2, zero dirs 1 -> 2).
DU nonzero total 28319 -> 324538603 (+324510284). All-phase du
total 28319 -> 324538603 (+324510284). Zero count 1 -> 2
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (4 -> 4).
Briefed set change vs TMPIMAGE338: status233 unchanged, release295 replaces release294, hangsynth221 unchanged, health299 replaces health298, assets317 replaces assets316, fuzz4 replaces fuzzfix3, push334 replaces push333, tmpimage339 replaces tmpimage338; no not-briefed dirs present at scan.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T14:42:58+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-fuzz4 | 324438835 | 26718 | 1 | 2026-12-12T14:42:50+02:00 | 2026-12-12T14:42:58+02:00 | ACTIVE (briefed, nonzero <24h, 0.000h) |
| tmp/phase-hangsynth221 | 99768 | 99768 | 8 | 2026-12-12T14:42:48+02:00 | 2026-12-12T14:42:48+02:00 | ACTIVE (briefed, nonzero <24h, 0.003h) |
| tmp/phase-health299 | 0 | 0 | 0 | 2026-12-12T14:42:54+02:00 | 2026-12-12T14:42:54+02:00 | ACTIVE/ZERO (briefed, zero <24h, 0.001h) |
| tmp/phase-push334 | 0 | 0 | 0 | 2026-12-12T14:41:45+02:00 | 2026-12-12T14:41:45+02:00 | ACTIVE/ZERO (briefed, zero <24h, 0.020h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-fuzz4, tmp/phase-hangsynth221, tmp/phase-health299, tmp/phase-push334.
Briefed-ACTIVE absent dirs at scan: tmp/phase-status233, tmp/phase-release295, tmp/phase-assets317 (excl. own).
Endprobe churn: scan 4 -> census end 4 (no added/gone at end re-check; snapshot table above is scan counts).
Not-briefed present: none.

Totals: PHASE_DIRS_EXCL_OWN 4 (NONZERO_PHASE_DIRS_LIVE 2,
ZERO_PHASE_DIRS_LIVE 2 depth≤2; briefed-ACTIVE dirs present
4 of 7 briefed slots excl. own at snapshot scan; census end 4 excl. own).
Nonzero depth≤2 total 126486 B; nonzero `du -sb` total
324538603 B (du exceeds depth≤2 for phase-fuzz4: below-depth2 bytes).
Oldest dir is phase-push334 2026-12-12T14:41:45+02:00 (by dir mtime);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T14:42:58+02:00. All `du -sb` rc0, no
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
reclaimable NOW 0 B. Remaining expected live only: 4 phase-* dirs present above (incl. 2 ZERO dirs; briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage339.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 4, NONZERO_PHASE_DIRS_LIVE 2,
ZERO_PHASE_DIRS_LIVE 2 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 126486,
NONZERO_TOTAL_BYTES_DU 324538603, ALL_PHASE_DU_TOTAL 324538603,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status233
tmp/phase-release295
tmp/phase-hangsynth221
tmp/phase-health299 tmp/phase-assets317
tmp/phase-fuzz4 tmp/phase-push334
tmp/phase-tmpimage339
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 126486-28319=98167,
28319-126486=-98167,
324538603-28319=324510284,
28319-324538603=-324510284,
4-3=1,
3-4=-1,
2-2=0,
2-1=1,
1-2=-1,
48397656064-48574853120=-177197056,
48574853120-48397656064=177197056,
48408055808-48397656064=10399744,
48397656064-48408055808=-10399744,
126486-126486=0,
48397656064, 48574853120, 48408055808,
-177197056, 177197056, 10399744, -10399744,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage339-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage339/seed-audit.md`,
  size token flipped 126486→126487, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage339-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage339-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage339-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage339-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage339.py`,
`logs/phase-tmpimage339-*.log`.
