# TMPIMAGE331 audit — `tmp/phase-*` census #331 (REPORT ONLY)
Lane TMPIMAGE331. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage331/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage331-*.log`.
Harness: `scripts/test-tmpimage331.py`.
Sources read: `TMPIMAGE330-AUDIT.md` (4 dirs excl. own 24180057 B,
trio ABSENT, stockxbl keeper + pit 389 B —
330 snapshot: 4 nonzero 24180057 B depth≤2, 0 ZERO, stale 0).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage331-census.log` (probe
  2026-12-12T14:30:01+02:00, cutoff 2026-12-11T14:30:01+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`, acpi/ counted for hangsynth217):
status231 audit ABSENT logs 1 scratch True;
release289 audit PRESENT-root 31447 logs 6 scratch False;
hangsynth217 audit PRESENT-acpi 99634 logs 7 scratch False;
health295 audit PRESENT-root 20144 logs 20 scratch False;
assets311 audit ABSENT logs 1 scratch True;
fuzz3 audit ABSENT logs 0 scratch True;
push331 audit PRESENT-root 4568 logs 4 scratch False;
tmpimage331 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-assets311 phase-fuzz3 phase-hangsynth217 phase-health295 phase-push331 phase-release289 phase-status231 phase-tmpimage331.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-assets311 phase-fuzz3 phase-status231 present).
Briefed-ACTIVE absent excl. own at scan: phase-release289 (audit PRESENT-root 31447, scratch False at probe), phase-hangsynth217 (audit PRESENT-acpi 99634, scratch False at probe), phase-health295 (audit PRESENT-root 20144, scratch False at probe), phase-push331 (audit PRESENT-root 4568, scratch False at probe).
Own `phase-tmpimage331` excluded from counts.
End churn in census log: none (4 -> 4 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Disk watch: census-live DF_FREE_LIVE 48810819584 at probe
 (census log). TMPIMAGE330 probe token 48885100544.
DF_FREE_END 48833155072 at census end.
Arithmetic: 33975-24180057=-24146082
Arithmetic: 24180057-33975=24146082
Arithmetic: 6345207-24651810=-18306603
Arithmetic: 24651810-6345207=18306603
Arithmetic: 4-4=0
Arithmetic: 3-4=-1
Arithmetic: 4-3=1
Arithmetic: 1-0=1
Arithmetic: 0-1=-1
Arithmetic: 48810819584-48885100544=-74280960
Arithmetic: 48885100544-48810819584=74280960
Arithmetic: 48833155072-48810819584=22335488
Arithmetic: 48810819584-48833155072=-22335488
Arithmetic: 48833155072-48885100544=-51945472
Arithmetic: 48810819584-48885067776=-74248192
Arithmetic: 48885067776-48810819584=74248192
Arithmetic: 6338367-27135=6311232
Arithmetic: 27135-6338367=-6311232
Live free vs TMPIMAGE330 probe by -74280960 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
48810819584 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 4
- NONZERO_PHASE_DIRS_LIVE 3
- ZERO_PHASE_DIRS_LIVE 1
- NONZERO_TOTAL_BYTES_DEPTH2 33975
- NONZERO_TOTAL_BYTES_DU 6345207
- ALL_PHASE_DU_TOTAL 6345207
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 48810819584
- DF_FREE_END 48833155072

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-330 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (1).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage331` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status231/release289/hangsynth217/health295/assets311/fuzz3/push331 + own — tmp/phase-status231 tmp/phase-release289 tmp/phase-hangsynth217 tmp/phase-health295 tmp/phase-assets311 tmp/phase-fuzz3 tmp/phase-push331 tmp/phase-tmpimage331 — 3 of 7 briefed present at snapshot scan: phase-assets311 phase-fuzz3 phase-status231);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING. Not-briefed present at scan: phase-release290 ZERO <24h (empty dir, not stale).

Derived ACTIVE live at probe: status231 audit ABSENT logs 1 scratch True; release289 audit PRESENT-root 31447 logs 6 scratch False; hangsynth217 audit PRESENT-acpi 99634 logs 7 scratch False; health295 audit PRESENT-root 20144 logs 20 scratch False; assets311 audit ABSENT logs 1 scratch True; fuzz3 audit ABSENT logs 0 scratch True; push331 audit PRESENT-root 4568 logs 4 scratch False; tmpimage331 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE330

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Phase dirs excl. own 4 -> 4 (+0; snapshot/volatility, briefed absent slots above may appear/disappear — lanes in flight at probe; release289/hangsynth217/health295/push331 absent at scan, not-briefed phase-release290 ZERO present, no unexpected stale dirs).
Depth≤2 nonzero total 24180057 -> 33975 (-24146082; nonzero dirs 4 -> 3, zero dirs 0 -> 1).
DU nonzero total 24651810 -> 6345207 (-18306603). All-phase du
total 24651810 -> 6345207 (-18306603). Zero count 0 -> 1
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (4 -> 4).
Briefed set change vs TMPIMAGE330: status231 replaces status230, release289 unchanged, hangsynth217 unchanged, health295 unchanged, assets311 replaces assets310, fuzz3 replaces fuzzfix2, push331 replaces push330, tmpimage331 replaces tmpimage330; phase-release290 ZERO present at scan is not in briefed ACTIVE set.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T14:30:01+02:00. Files = depth≤2
file count this lane. Note: phase-fuzz3 newest
2026-12-12T14:30:02+02:00 recorded 1s after probe timestamp
(concurrent sibling write during scan; age rounds to -0.000h).

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-assets311 | 2724 | 2724 | 1 | 2026-12-12T14:29:47+02:00 | 2026-12-12T14:29:47+02:00 | ACTIVE (briefed, nonzero <24h, 0.004h) |
| tmp/phase-fuzz3 | 6338367 | 27135 | 3 | 2026-12-12T14:29:13+02:00 | 2026-12-12T14:30:02+02:00 | ACTIVE (briefed, nonzero <24h, -0.000h) |
| tmp/phase-release290 | 0 | 0 | 0 | 2026-12-12T14:29:55+02:00 | 2026-12-12T14:29:55+02:00 | ZERO (depth≤2 size 0, 0.002h) |
| tmp/phase-status231 | 4116 | 4116 | 1 | 2026-12-12T14:29:45+02:00 | 2026-12-12T14:29:45+02:00 | ACTIVE (briefed, nonzero <24h, 0.005h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-assets311, tmp/phase-fuzz3, tmp/phase-status231.
Briefed-ACTIVE absent dirs at scan: tmp/phase-release289, tmp/phase-hangsynth217, tmp/phase-health295, tmp/phase-push331 (excl. own).
Endprobe churn: scan 4 -> census end 4 (no added/gone at end re-check; snapshot table above is scan counts).
Not-briefed present: tmp/phase-release290 ZERO <24h.

Totals: PHASE_DIRS_EXCL_OWN 4 (NONZERO_PHASE_DIRS_LIVE 3,
ZERO_PHASE_DIRS_LIVE 1 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 4 excl. own).
Nonzero depth≤2 total 33975 B; nonzero `du -sb` total
6345207 B (depth≤2 differs from du: fuzz3 below-depth2 bytes 6311232).
Oldest dir is phase-fuzz3 2026-12-12T14:29:13+02:00 (by dir mtime);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T14:30:01+02:00. All `du -sb` rc0, no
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
every live phase-* dir is briefed ACTIVE, ZERO <24h, or not-briefed ZERO <24h by dir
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
reclaimable NOW 0 B. Remaining expected live only: 4 phase-* dirs present above (incl. 1 ZERO dirs; briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage331.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 4, NONZERO_PHASE_DIRS_LIVE 3,
ZERO_PHASE_DIRS_LIVE 1 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 33975,
NONZERO_TOTAL_BYTES_DU 6345207, ALL_PHASE_DU_TOTAL 6345207,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status231
tmp/phase-release289
tmp/phase-hangsynth217
tmp/phase-health295 tmp/phase-assets311
tmp/phase-fuzz3 tmp/phase-push331
tmp/phase-tmpimage331
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 33975-24180057=-24146082,
24180057-33975=24146082,
6345207-24651810=-18306603,
24651810-6345207=18306603,
4-4=0,
3-4=-1,
1-0=1,
48810819584, 48885100544, 48833155072,
-74280960, 74280960, 22335488,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage331-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage331/seed-audit.md`,
  size token flipped 33975→33976, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage331-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage331-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage331-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage331-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage331.py`,
`logs/phase-tmpimage331-*.log`.
