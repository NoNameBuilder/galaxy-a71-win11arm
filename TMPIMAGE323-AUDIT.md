# TMPIMAGE323 audit — `tmp/phase-*` census #323 (REPORT ONLY)
Lane TMPIMAGE323. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage323/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage323-*.log`.
Harness: `scripts/test-tmpimage323.py`.
Sources read: `TMPIMAGE322-AUDIT.md` (4 dirs excl. own 231431 B,
4 nonzero 231431 B depth≤2 / 231431 B du, 0 zero, stale 0,
stockxbl keeper 4194304 B; trio ABSENT DELETED-BY-USER-ORDER,
conditional 0 B crossings MOOT, pit file 389 B — 322 snapshot).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage323-census.log` (probe
  2026-12-12T14:07:36+02:00, cutoff 2026-12-11T14:07:36+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`, acpi/ counted for hangsynth214):
status226 audit PRESENT-root 61186 logs 6 scratch False;
release283 audit PRESENT-root 31837 logs 1 scratch True;
hangsynth214 audit PRESENT-acpi 84021 logs 5 scratch False;
health291 audit ABSENT logs 1 scratch True;
assets304 audit PRESENT-root 28660 logs 4 scratch True;
fuzz2 audit ABSENT logs 0 scratch False;
push325 audit PRESENT-root 5492 logs 10 scratch False;
tmpimage323 audit ABSENT logs 1 scratch True;
fuzzfix1 audit PRESENT-root 5378 logs 7 scratch False.
ACTIVE_NAMES phase-assets304 phase-fuzz2 phase-hangsynth214 phase-health291 phase-push325 phase-release283 phase-status226 phase-tmpimage323.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-assets304 phase-health291 phase-release283 present).
Briefed-ACTIVE absent excl. own at scan: phase-status226 (audit PRESENT-root 61186, scratch False at probe), phase-hangsynth214 (audit PRESENT-acpi 84021, scratch False at probe), phase-fuzz2 (audit ABSENT, logs 0, scratch False at probe), phase-push325 (audit PRESENT-root 5492, scratch False at probe).
Own `phase-tmpimage323` excluded from counts.
End churn in census log: none (3 -> 3 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Disk watch: census-live DF_FREE_LIVE 48756670464 at probe
 (census log). TMPIMAGE322 probe token 48839106560.
DF_FREE_END 48767868928 at census end.
Arithmetic: 22718-231431=-208713
Arithmetic: 231431-22718=208713
Arithmetic: 3-4=-1
Arithmetic: 4-3=1
Arithmetic: 48756670464-48839106560=-82436096
Arithmetic: 48756670464-6454370304=42302300160
Arithmetic: 48767868928-48756670464=11198464
Live free vs TMPIMAGE322 probe by -82436096 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
48756670464 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 3
- NONZERO_PHASE_DIRS_LIVE 1
- ZERO_PHASE_DIRS_LIVE 2
- NONZERO_TOTAL_BYTES_DEPTH2 22718
- NONZERO_TOTAL_BYTES_DU 22718
- ALL_PHASE_DU_TOTAL 22718
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 48756670464
- DF_FREE_END 48767868928

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-322 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage323` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status226/release283/hangsynth214/health291/assets304/fuzz2/push325 + own — tmp/phase-status226 tmp/phase-release283 tmp/phase-hangsynth214 tmp/phase-health291 tmp/phase-assets304 tmp/phase-fuzz2 tmp/phase-push325 tmp/phase-tmpimage323 — 3 of 7 briefed present at snapshot scan: phase-assets304 phase-health291 phase-release283);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING.
Prior-lane alias note: phase-fuzzfix1 (TMPIMAGE322 briefed stem) audit PRESENT-root 5378 logs 7 scratch False at probe, dir absent, not counted; briefed shorthand fuzz2 governs ACTIVE_NAMES above.

Derived ACTIVE live at probe: status226 audit PRESENT-root 61186 logs 6 scratch False; release283 audit PRESENT-root 31837 logs 1 scratch True; hangsynth214 audit PRESENT-acpi 84021 logs 5 scratch False; health291 audit ABSENT logs 1 scratch True; assets304 audit PRESENT-root 28660 logs 4 scratch True; fuzz2 audit ABSENT logs 0 scratch False; push325 audit PRESENT-root 5492 logs 10 scratch False; tmpimage323 audit ABSENT logs 1 scratch True; fuzzfix1 audit PRESENT-root 5378 logs 7 scratch False.

## Delta vs TMPIMAGE322

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Phase dirs excl. own 4 -> 3 (-1; snapshot/volatility, briefed absent slots above may appear/disappear — lanes in flight at probe).
Depth≤2 nonzero total 231431 -> 22718 (-208713; nonzero dirs 4 -> 1, zero dirs 0 -> 2).
DU nonzero total 231431 -> 22718 (-208713). All-phase du
total 231431 -> 22718 (-208713). Zero count 0 -> 2
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (3 -> 3).
Briefed set change vs TMPIMAGE322: status226 replaces status225, release283 replaces release281, hangsynth214 replaces hangsynth213, health291 replaces health289, assets304 replaces assets302, fuzz2 replaces fuzzfix1 (fuzzfix1 audit PRESENT-root 5378, scratch False at probe), tmpimage323 replaces tmpimage322; push325 unchanged.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T14:07:36+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-assets304 | 22718 | 22718 | 2 | 2026-12-12T14:07:00+02:00 | 2026-12-12T14:07:16+02:00 | ACTIVE (briefed, nonzero <24h, 0.006h) |
| tmp/phase-health291 | 0 | 0 | 0 | 2026-12-12T14:07:05+02:00 | 2026-12-12T14:07:05+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.009h) |
| tmp/phase-release283 | 0 | 0 | 0 | 2026-12-12T14:07:10+02:00 | 2026-12-12T14:07:10+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.007h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-assets304, tmp/phase-health291, tmp/phase-release283.
Briefed-ACTIVE absent dirs at scan: tmp/phase-status226, tmp/phase-hangsynth214, tmp/phase-fuzz2, tmp/phase-push325 (excl. own).
Endprobe churn: scan 3 -> census end 3 (no added/gone at end re-check; snapshot table above is scan counts).

Totals: PHASE_DIRS_EXCL_OWN 3 (NONZERO_PHASE_DIRS_LIVE 1,
ZERO_PHASE_DIRS_LIVE 2 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 3 excl. own).
Nonzero depth≤2 total 22718 B; nonzero `du -sb` total
22718 B (depth≤2 == du for all live dirs this census).
Oldest dir is phase-assets304 2026-12-12T14:07:00+02:00 (0.006h old by newest);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T14:07:36+02:00. All `du -sb` rc0, no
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
reclaimable NOW 0 B. Remaining expected live only: 3 ACTIVE
lane scratch dirs present above (incl. 2 ZERO briefed dirs; briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage323.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 3, NONZERO_PHASE_DIRS_LIVE 1,
ZERO_PHASE_DIRS_LIVE 2 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 22718,
NONZERO_TOTAL_BYTES_DU 22718, ALL_PHASE_DU_TOTAL 22718,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status226
tmp/phase-release283 tmp/phase-hangsynth214
tmp/phase-health291 tmp/phase-assets304
tmp/phase-fuzz2 tmp/phase-push325
tmp/phase-tmpimage323 tmp/phase-fuzzfix1
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 22718-231431=-208713,
231431-22718=208713,
3-4=-1,
48756670464, 48839106560, 48767868928, 6454370304,
-82436096, 42302300160,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage323-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage323/seed-audit.md`,
  size token flipped 22718→22719, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage323-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage323-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage323-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage323-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage323.py`,
`logs/phase-tmpimage323-*.log`.
