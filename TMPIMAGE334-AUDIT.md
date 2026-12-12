# TMPIMAGE334 audit — `tmp/phase-*` census #334 (REPORT ONLY)
Lane TMPIMAGE334. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage334/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage334-*.log`.
Harness: `scripts/test-tmpimage334.py`.
Sources read: `TMPIMAGE333-AUDIT.md` (3 dirs excl. own 54097 B,
trio ABSENT, stockxbl keeper + pit 389 B —
333 snapshot: 1 nonzero 54097 B depth≤2, 2 ZERO, stale 0).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage334-census.log` (probe
  2026-12-12T14:36:04+02:00, cutoff 2026-12-11T14:36:04+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`, acpi/ counted for hangsynth219):
status231 audit PRESENT-root 52919 logs 6 scratch False;
release292 audit PRESENT-root 32365 logs 1 scratch True;
hangsynth219 audit ABSENT logs 0 scratch False;
health296 audit PRESENT-root 20936 logs 21 scratch False;
assets313 audit PRESENT-root 31855 logs 4 scratch True;
fuzz3 audit PRESENT-root 30200 logs 2 scratch True;
push332 audit PRESENT-root 4885 logs 4 scratch False;
tmpimage334 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-assets313 phase-fuzz3 phase-hangsynth219 phase-health296 phase-push332 phase-release292 phase-status231 phase-tmpimage334.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-assets313 phase-fuzz3 phase-release292 present).
Briefed-ACTIVE absent excl. own at scan: phase-status231 (audit PRESENT-root 52919, scratch False at probe), phase-hangsynth219 (audit ABSENT, scratch False at probe), phase-health296 (audit PRESENT-root 20936, scratch False at probe), phase-push332 (audit PRESENT-root 4885, scratch False at probe).
Own `phase-tmpimage334` excluded from counts.
End churn in census log: none (4 -> 4 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Disk watch: census-live DF_FREE_LIVE 48703946752 at probe
 (census log). TMPIMAGE333 probe token 48715964416.
DF_FREE_END 48692748288 at census end.
Arithmetic: 80019-54097=25922
Arithmetic: 54097-80019=-25922
Arithmetic: 6419364-6403210=16154
Arithmetic: 6403210-6419364=-16154
Arithmetic: 4-3=1
Arithmetic: 3-4=-1
Arithmetic: 3-1=2
Arithmetic: 1-3=-2
Arithmetic: 1-2=-1
Arithmetic: 2-1=1
Arithmetic: 48703946752-48715964416=-12017664
Arithmetic: 48715964416-48703946752=12017664
Arithmetic: 48692748288-48703946752=-11198464
Arithmetic: 48703946752-48692748288=11198464
Arithmetic: 48692748288-48715964416=-23216128
Arithmetic: 48715964416-48692748288=23216128
Arithmetic: 48692748288-48731131904=-38383616
Arithmetic: 48731131904-48692748288=38383616
Arithmetic: 6419364-80019=6339345
Arithmetic: 80019-6419364=-6339345
Live free vs TMPIMAGE333 probe by -12017664 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
48703946752 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 4
- NONZERO_PHASE_DIRS_LIVE 3
- ZERO_PHASE_DIRS_LIVE 1
- NONZERO_TOTAL_BYTES_DEPTH2 80019
- NONZERO_TOTAL_BYTES_DU 6419364
- ALL_PHASE_DU_TOTAL 6419364
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 48703946752
- DF_FREE_END 48692748288

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-333 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (1).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage334` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status231/release292/hangsynth219/health296/assets313/fuzz3/push332 + own — tmp/phase-status231 tmp/phase-release292 tmp/phase-hangsynth219 tmp/phase-health296 tmp/phase-assets313 tmp/phase-fuzz3 tmp/phase-push332 tmp/phase-tmpimage334 — 3 of 7 briefed present at snapshot scan: phase-assets313 phase-fuzz3 phase-release292);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING. Not-briefed present at scan: phase-shafix110 (ZERO, <24h, not briefed ACTIVE, not STALE-CANDIDATE).

Derived ACTIVE live at probe: status231 audit PRESENT-root 52919 logs 6 scratch False; release292 audit PRESENT-root 32365 logs 1 scratch True; hangsynth219 audit ABSENT logs 0 scratch False; health296 audit PRESENT-root 20936 logs 21 scratch False; assets313 audit PRESENT-root 31855 logs 4 scratch True; fuzz3 audit PRESENT-root 30200 logs 2 scratch True; push332 audit PRESENT-root 4885 logs 4 scratch False; tmpimage334 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE333

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Phase dirs excl. own 3 -> 4 (+1; snapshot/volatility, briefed absent slots above may appear/disappear — lanes in flight at probe; status231/hangsynth219/health296/push332 absent at scan, no unexpected stale dirs; not-briefed ZERO phase-shafix110 present).
Depth≤2 nonzero total 54097 -> 80019 (+25922; nonzero dirs 1 -> 3, zero dirs 2 -> 1).
DU nonzero total 6403210 -> 6419364 (+16154). All-phase du
total 6403210 -> 6419364 (+16154). Zero count 2 -> 1
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (4 -> 4).
Briefed set change vs TMPIMAGE333: status231 unchanged, release292 replaces release291, hangsynth219 replaces hangsynth218, health296 unchanged, assets313 replaces assets312, fuzz3 unchanged, push332 unchanged, tmpimage334 replaces tmpimage333; not-briefed phase-shafix110 ZERO present at scan.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T14:36:04+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-assets313 | 26841 | 26841 | 3 | 2026-12-12T14:36:01+02:00 | 2026-12-12T14:36:01+02:00 | ACTIVE (briefed, nonzero <24h, 0.001h) |
| tmp/phase-fuzz3 | 6387914 | 48569 | 10 | 2026-12-12T14:34:58+02:00 | 2026-12-12T14:34:58+02:00 | ACTIVE (briefed, nonzero <24h, 0.018h) |
| tmp/phase-release292 | 4609 | 4609 | 1 | 2026-12-12T14:35:07+02:00 | 2026-12-12T14:35:07+02:00 | ACTIVE (briefed, nonzero <24h, 0.016h) |
| tmp/phase-shafix110 | 0 | 0 | 0 | 2026-12-12T14:35:56+02:00 | 2026-12-12T14:35:56+02:00 | ZERO (not-briefed, depth≤2 size 0, <24h, 0.002h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-assets313, tmp/phase-fuzz3, tmp/phase-release292.
Briefed-ACTIVE absent dirs at scan: tmp/phase-status231, tmp/phase-hangsynth219, tmp/phase-health296, tmp/phase-push332 (excl. own).
Endprobe churn: scan 4 -> census end 4 (no added/gone at end re-check; snapshot table above is scan counts).
Not-briefed present: tmp/phase-shafix110 (ZERO <24h, not STALE-CANDIDATE).

Totals: PHASE_DIRS_EXCL_OWN 4 (NONZERO_PHASE_DIRS_LIVE 3,
ZERO_PHASE_DIRS_LIVE 1 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 4 excl. own).
Nonzero depth≤2 total 80019 B; nonzero `du -sb` total
6419364 B (depth≤2 differs from du: fuzz3 below-depth2 bytes 6339345).
Oldest dir is phase-fuzz3 2026-12-12T14:34:58+02:00 (by dir mtime);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T14:36:04+02:00. All `du -sb` rc0, no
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
every live phase-* dir is briefed ACTIVE, ZERO not-briefed <24h, or briefed ACTIVE by dir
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
reclaimable NOW 0 B. Remaining expected live only: 4 phase-* dirs present above (incl. 1 ZERO dir; briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage334.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 4, NONZERO_PHASE_DIRS_LIVE 3,
ZERO_PHASE_DIRS_LIVE 1 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 80019,
NONZERO_TOTAL_BYTES_DU 6419364, ALL_PHASE_DU_TOTAL 6419364,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status231
tmp/phase-release292
tmp/phase-hangsynth219
tmp/phase-health296 tmp/phase-assets313
tmp/phase-fuzz3 tmp/phase-push332
tmp/phase-tmpimage334
tmp/phase-shafix110
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 80019-54097=25922,
54097-80019=-25922,
6419364-6403210=16154,
6403210-6419364=-16154,
4-3=1,
3-4=-1,
3-1=2,
1-3=-2,
1-2=-1,
2-1=1,
48703946752, 48715964416, 48692748288,
-12017664, 12017664, -11198464,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage334-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage334/seed-audit.md`,
  size token flipped 80019→80020, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage334-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage334-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage334-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage334-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage334.py`,
`logs/phase-tmpimage334-*.log`.
