# TMPIMAGE327 audit — `tmp/phase-*` census #327 (REPORT ONLY)
Lane TMPIMAGE327. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage327/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage327-*.log`.
Harness: `scripts/test-tmpimage327.py`.
Sources read: `TMPIMAGE326-AUDIT.md` (4 dirs excl. own 25199643 B,
trio ABSENT, stockxbl keeper + pit 389 B —
326 snapshot: 3 nonzero, stale 0).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage327-census.log` (probe
  2026-12-12T14:20:01+02:00, cutoff 2026-12-11T14:20:01+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`, acpi/ counted for hangsynth216):
status228 audit PRESENT-root 65312 logs 6 scratch False;
release287 audit PRESENT-root 32467 logs 1 scratch True;
hangsynth216 audit ABSENT logs 1 scratch True;
health293 audit PRESENT-root 18225 logs 20 scratch False;
assets308 audit ABSENT logs 4 scratch True;
fuzzfix2 audit ABSENT logs 0 scratch False;
push329 audit ABSENT logs 0 scratch True;
tmpimage327 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-assets308 phase-hangsynth216 phase-push329 phase-release287 phase-tmpimage327.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed slots excl. own (phase-assets308 phase-hangsynth216 phase-push329 phase-release287 present).
Briefed-ACTIVE absent excl. own at scan: phase-status228 (audit PRESENT-root 65312, scratch False at probe), phase-health293 (audit PRESENT-root 18225, scratch False at probe), phase-fuzzfix2 (audit ABSENT, scratch False at probe).
Own `phase-tmpimage327` excluded from counts.
End churn in census log: none (4 -> 4 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern. Rollover churn between pre-census quick probe and census probe (outside census scan): release287 audit ABSENT -> PRESENT-root 32467, assets308 logs 0 scratch False -> logs 4 scratch True — probe snapshot table below governs. Successor probe (assets309/push330/release288/health294/status229/hangsynth217/fuzzfix3): all audit ABSENT logs 0 scratch False at probe, none present.
Disk watch: census-live DF_FREE_LIVE 48691466240 at probe
 (census log). TMPIMAGE326 probe token 48759386112.
DF_FREE_END 48691466240 at census end.
Arithmetic: 2756-25199643=-25196887
Arithmetic: 25199643-2756=25196887
Arithmetic: 2756-25256993=-25254237
Arithmetic: 25256993-2756=25254237
Arithmetic: 4-4=0
Arithmetic: 1-3=-2
Arithmetic: 3-1=2
Arithmetic: 48691466240-48759386112=-67919872
Arithmetic: 48759386112-48691466240=67919872
Arithmetic: 48691466240-48691466240=0
Arithmetic: 48691466240-6454370304=42237095936
Live free vs TMPIMAGE326 probe by -67919872 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
48691466240 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 4
- NONZERO_PHASE_DIRS_LIVE 1
- ZERO_PHASE_DIRS_LIVE 3
- NONZERO_TOTAL_BYTES_DEPTH2 2756
- NONZERO_TOTAL_BYTES_DU 2756
- ALL_PHASE_DU_TOTAL 2756
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 48691466240
- DF_FREE_END 48691466240

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-326 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (3).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage327` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status228/release287/hangsynth216/health293/assets308/fuzzfix2/push329 + own — tmp/phase-status228 tmp/phase-release287 tmp/phase-hangsynth216 tmp/phase-health293 tmp/phase-assets308 tmp/phase-fuzzfix2 tmp/phase-push329 tmp/phase-tmpimage327 — 4 of 7 briefed present at snapshot scan: phase-assets308 phase-hangsynth216 phase-push329 phase-release287; no derive-live successor present);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING.

Derived ACTIVE live at probe: status228 audit PRESENT-root 65312 logs 6 scratch False; release287 audit PRESENT-root 32467 logs 1 scratch True; hangsynth216 audit ABSENT logs 1 scratch True; health293 audit PRESENT-root 18225 logs 20 scratch False; assets308 audit ABSENT logs 4 scratch True; fuzzfix2 audit ABSENT logs 0 scratch False; push329 audit ABSENT logs 0 scratch True; tmpimage327 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE326

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Phase dirs excl. own 4 -> 4 (+0; snapshot/volatility, briefed absent slots above may appear/disappear — lanes in flight at probe; status228/health293/fuzzfix2 absent at scan, no unexpected stale dirs).
Depth≤2 nonzero total 25199643 -> 2756 (-25196887; nonzero dirs 3 -> 1, zero dirs 1 -> 3).
DU nonzero total 25256993 -> 2756 (-25254237). All-phase du
total 25256993 -> 2756 (-25254237). Zero count 1 -> 3
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (4 -> 4).
Briefed set change vs TMPIMAGE326: status228 unchanged, release287 replaces release285, hangsynth216 unchanged, health293 replaces health292, assets308 replaces assets306/assets307, fuzzfix2 replaces fuzz2, push329 replaces push328, tmpimage327 replaces tmpimage326; no derive-live successor present at probe.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T14:20:01+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-assets308 | 2756 | 2756 | 1 | 2026-12-12T14:19:47+02:00 | 2026-12-12T14:19:47+02:00 | ACTIVE (briefed, nonzero <24h, 0.004h) |
| tmp/phase-hangsynth216 | 0 | 0 | 0 | 2026-12-12T14:19:28+02:00 | 2026-12-12T14:19:28+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.009h) |
| tmp/phase-push329 | 0 | 0 | 0 | 2026-12-12T14:19:24+02:00 | 2026-12-12T14:19:24+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.010h) |
| tmp/phase-release287 | 0 | 0 | 0 | 2026-12-12T14:19:01+02:00 | 2026-12-12T14:19:01+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.017h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-assets308, tmp/phase-hangsynth216, tmp/phase-push329, tmp/phase-release287.
Briefed-ACTIVE absent dirs at scan: tmp/phase-status228, tmp/phase-health293, tmp/phase-fuzzfix2 (excl. own).
Endprobe churn: scan 4 -> census end 4 (no added/gone at end re-check; snapshot table above is scan counts).
Not-briefed present: none.

Totals: PHASE_DIRS_EXCL_OWN 4 (NONZERO_PHASE_DIRS_LIVE 1,
ZERO_PHASE_DIRS_LIVE 3 depth≤2; briefed-ACTIVE dirs present
4 of 7 briefed slots excl. own at snapshot scan; census end 4 excl. own).
Nonzero depth≤2 total 2756 B; nonzero `du -sb` total
2756 B (depth≤2 == du this census).
Oldest dir is phase-release287 2026-12-12T14:19:01+02:00 (0.017h old by newest);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T14:20:01+02:00. All `du -sb` rc0, no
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
reclaimable NOW 0 B. Remaining expected live only: 4 phase-* dirs present above (incl. 3 ZERO dirs; briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage327.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 4, NONZERO_PHASE_DIRS_LIVE 1,
ZERO_PHASE_DIRS_LIVE 3 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 2756,
NONZERO_TOTAL_BYTES_DU 2756, ALL_PHASE_DU_TOTAL 2756,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status228
tmp/phase-release287
tmp/phase-hangsynth216
tmp/phase-health293 tmp/phase-assets308
tmp/phase-fuzzfix2 tmp/phase-push329
tmp/phase-tmpimage327
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 2756-25199643=-25196887,
25199643-2756=25196887,
2756-25256993=-25254237,
25256993-2756=25254237,
4-4=0,
1-3=-2,
3-1=2,
48691466240, 48759386112, 6454370304,
-67919872, 67919872, 42237095936,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage327-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage327/seed-audit.md`,
  size token flipped 2756→2757, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage327-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage327-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage327-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage327-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage327.py`,
`logs/phase-tmpimage327-*.log`.
